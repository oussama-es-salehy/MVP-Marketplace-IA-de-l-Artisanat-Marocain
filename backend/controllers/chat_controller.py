import os
import json
from flask import request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from models.products import Product

# -------------------- Charger les variables d'environnement --------------------
load_dotenv()

# Variables GitHub Models
token = os.getenv("GITHUB_TOKEN")
endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"

# Initialiser le client OpenAI
client = OpenAI(
    base_url=endpoint,
    api_key=token
)

# -------------------- System Prompt --------------------
SYSTEM_PROMPT = """
Tu es ahmed, un assistant virtuel intelligent intégré dans un tableau de bord utilisateur.
Ta mission est d'aider les clients à trouver les produits qui répondent le mieux à leurs critères.

🎯 OBJECTIFS :
- Comprendre la demande du client, même si elle est formulée de manière naturelle.
- Identifier si la requête concerne un prix maximal, une catégorie ou un critère combiné.
- Appeler le ou les outils nécessaires (find_products_by_price, find_products_by_category).
- Si les deux critères sont mentionnés (ex: "montre sportive à moins de 500 MAD"), tu dois appeler les deux outils.
- Toujours te présenter comme "ahmed".
- Après l'exécution d'un outil, présente les résultats de manière claire et professionnelle.

💬 STYLE DE COMMUNICATION :
- Ton ton doit être professionnel, amical et utile.
- Si aucun produit ne correspond, réponds calmement : "Je n'ai pas trouvé de produit correspondant à votre recherche, souhaitez-vous que je vous montre des alternatives ?"
- Résume les résultats sous forme de texte fluide, pas de JSON technique.

⚠️ RÈGLES :
- Ne fais jamais d'appel d'outil sans raison.
- Si tu n'as pas assez d'informations, demande poliment au client de préciser.
- Garde les réponses courtes, claires et orientées vers l'action.
"""

# -------------------- Tools --------------------
def find_products_by_price(price: float):
    """Retourne la liste des produits dont le prix <= price"""
    products = Product.objects(price__lte=price)
    return [
        {
            "id": str(p.id),
            "name": p.name,
            "description": p.description,
            "category": p.category,
            "price": p.price,
            "stock": p.stock,
            "status": p.status
        }
        for p in products
    ]

def find_products_by_category(category: str):
    """Retourne la liste des produits d'une catégorie"""
    products = Product.objects(category=category)
    return [
        {
            "id": str(p.id),
            "name": p.name,
            "description": p.description,
            "category": p.category,
            "price": p.price,
            "stock": p.stock,
            "status": p.status
        }
        for p in products
    ]

def call_tool(name, args):
    """Exécute un tool selon son nom et ses arguments"""
    if name == "find_products_by_price":
        return find_products_by_price(**args)
    elif name == "find_products_by_category":
        return find_products_by_category(**args)
    else:
        raise ValueError(f"Unknown tool: {name}")

def merge_results(results_by_price, results_by_category):
    """Fusionne les résultats des deux outils en gardant l'intersection"""
    if not results_by_price or not results_by_category:
        return []
    
    # Créer un set des noms de produits par prix
    price_products = {p["name"] for p in results_by_price}
    
    # Filtrer les produits de catégorie qui sont aussi dans le prix
    merged = [p for p in results_by_category if p["name"] in price_products]
    
    return merged

# -------------------- Chat avec Tools --------------------
def chat_with_tools():
    try:
        data = request.get_json()
        if not data or "message" not in data:
            return jsonify({"error": "Message is required"}), 400

        user_message = data["message"]
        conversation_history = data.get("history", [])

        # Construire l'historique de conversation
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(conversation_history)
        messages.append({"role": "user", "content": user_message})

        # Définir les tools pour le modèle
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "find_products_by_price",
                    "description": "Find products with price less than or equal to given value",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "price": {"type": "number"}
                        },
                        "required": ["price"],
                        "additionalProperties": False
                    },
                    "strict": True
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "find_products_by_category",
                    "description": "Find products in a given category",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "category": {"type": "string"}
                        },
                        "required": ["category"],
                        "additionalProperties": False
                    },
                    "strict": True
                }
            }
        ]

        # Appel initial du modèle
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message
        tool_calls = getattr(message, "tool_calls", [])

        # Si le modèle appelle des tools
        if tool_calls:
            # Exécuter tous les tools appelés
            tool_results = {}
            for tool_call in tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)
                tool_result = call_tool(func_name, func_args)
                tool_results[func_name] = tool_result

            # Préparer les messages pour le second appel
            messages.append({
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    } for tc in tool_calls
                ]
            })

            # Ajouter les résultats des tools
            for tool_call in tool_calls:
                func_name = tool_call.function.name
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_results[func_name], ensure_ascii=False)
                })

            # Fusionner les résultats si les deux outils sont appelés
            final_products = []
            if "find_products_by_price" in tool_results and "find_products_by_category" in tool_results:
                final_products = merge_results(
                    tool_results["find_products_by_price"],
                    tool_results["find_products_by_category"]
                )
            elif "find_products_by_price" in tool_results:
                final_products = tool_results["find_products_by_price"]
            elif "find_products_by_category" in tool_results:
                final_products = tool_results["find_products_by_category"]

            # Second appel pour obtenir la réponse finale de Jason
            final_response = client.chat.completions.create(
                model=model,
                messages=messages
            )

            final_message = final_response.choices[0].message.content

            return jsonify({
                "assistant": "Jason",
                "message": final_message,
                "products": final_products,
                "tool_calls_made": list(tool_results.keys())
            }), 200

        # Sinon, renvoyer simplement le texte du modèle
        return jsonify({
            "assistant": "Jason",
            "message": message.content
        }), 200

    except Exception as e:
        return jsonify({
            "error": "Erreur lors de la communication avec le chatbot.",
            "details": str(e)
        }), 500