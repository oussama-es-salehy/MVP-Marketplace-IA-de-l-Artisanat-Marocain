from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Service for Moroccan Marketplace")

# Allow CORS for the frontend/backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProductInfo(BaseModel):
    name: str
    category: str
    material: str = None

class TranslateText(BaseModel):
    text: str
    target_lang: str = "en"

@app.get("/")
def read_root():
    return {"status": "AI Service is running"}

@app.post("/ai/generate-description")
def generate_description(info: ProductInfo):
    """
    Mock endpoint for generating a product description.
    In a real scenario, this would call OpenAI API or a local LLM.
    """
    try:
        # Mock logic based on input
        material_str = f" en {info.material}" if info.material else ""
        title = f"{info.name}{material_str} authentique"
        description = (
            f"Ce magnifique {info.name.lower()} est une pièce d'artisanat marocain unique. "
            f"Idéal pour la catégorie {info.category}, il apportera une touche d'authenticité à votre intérieur. "
            f"Chaque détail a été soigneusement travaillé par nos artisans."
        )
        
        return {
            "title": title.capitalize(),
            "description": description
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ai/translate")
def translate(req: TranslateText):
    """
    Mock endpoint for translation.
    """
    try:
        # Mock translation logic
        if req.target_lang == "en":
            mock_translation = f"[Mock English translation of: {req.text}]"
        else:
            mock_translation = f"[Mock translation to {req.target_lang} of: {req.text}]"
            
        return {"translated_text": mock_translation}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
