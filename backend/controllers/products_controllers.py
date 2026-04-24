from flask import jsonify, request
from models.products import Product
from datetime import datetime

# -------------------- CREATE --------------------
def create_product():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"message": "You didn't send any data in body"}), 400
        
        # Get the authenticated user
        user = getattr(request, 'current_user', None)
        if not user:
            return jsonify({"message": "User not authenticated"}), 401
        
        product = Product(
            name=data.get('name'),
            description=data.get('description', ''),
            category=data.get('category'),
            price=data.get('price', 0.0),
            stock=data.get('stock', 0),
            status=data.get('status', "available"),
            created_by=user  # Use the authenticated user
        )
        product.save()
        
        # Return the created product with proper format
        product_dict = {
            "id": str(product.id),
            "_id": str(product.id),
            "name": product.name,
            "description": product.description,
            "category": product.category,
            "price": product.price,
            "stock": product.stock,
            "status": product.status,
            "created_at": product.created_at,
            "updated_at": product.updated_at
        }
        
        return jsonify({"message": "Product created", "product": product_dict}), 201
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500


# -------------------- GET ALL --------------------
def get_all_products():
    try:    
        user = getattr(request, 'current_user', None)
        if not user:
            return jsonify({"message": "User not authenticated"}), 401
        
        products = Product.objects()
        
        product_list = []
        for product in products:
            product_dict = {
                "id": str(product.id),
                "_id": str(product.id),
                "name": product.name,
                "description": product.description,
                "category": product.category,
                "price": product.price,
                "stock": product.stock,
                "status": product.status,
                "created_at": product.created_at,
                "updated_at": product.updated_at
            }
            product_list.append(product_dict)
        
        return jsonify({"message": "Products list", "products": product_list}), 200
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500


# -------------------- GET ONE --------------------
def get_product(product_id):
    try:
        product = Product.objects(id=product_id).first()
        if not product:
            return jsonify({"message": "Product not found"}), 404
            
        product_dict = {
            "id": str(product.id),
            "_id": str(product.id),
            "name": product.name,
            "description": product.description,
            "category": product.category,
            "price": product.price,
            "stock": product.stock,
            "status": product.status,
            "created_at": product.created_at,
            "updated_at": product.updated_at
        }
        
        return jsonify({"message": "Product details", "product": product_dict}), 200
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500


# -------------------- UPDATE --------------------
def update_product(product_id):
    try:
        data = request.get_json()
        product = Product.objects(id=product_id).first()
        
        if not product:
            return jsonify({"message": "Product not found"}), 404
        
        # Update fields if provided
        if 'name' in data:
            product.name = data['name']
        if 'description' in data:
            product.description = data['description']
        if 'category' in data:
            product.category = data['category']
        if 'price' in data:
            product.price = data['price']
        if 'stock' in data:
            product.stock = data['stock']
        if 'status' in data:
            product.status = data['status']
        if 'created_by' in data:
            product.created_by = data['created_by']
            
        # Update timestamp
        product.updated_at = datetime.utcnow()
        product.save()
        
        # Return updated product
        product_dict = {
            "id": str(product.id),
            "_id": str(product.id),
            "name": product.name,
            "description": product.description,
            "category": product.category,
            "price": product.price,
            "stock": product.stock,
            "status": product.status,
            "created_at": product.created_at,
            "updated_at": product.updated_at
        }
        
        return jsonify({"message": "Product updated", "product": product_dict}), 200
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500


# -------------------- DELETE --------------------
def delete_product(product_id):
    try:
        product = Product.objects(id=product_id).first()
        
        if not product:
            return jsonify({"message": "Product not found"}), 404
            
        product.delete()
        return jsonify({"message": "Product deleted successfully"}), 200
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500


# -------------------- APPROVE --------------------
def approve_product(product_id):
    try:
        product = Product.objects(id=product_id).first()
        
        if not product:
            return jsonify({"message": "Product not found"}), 404
            
        product.status = "approved"
        product.updated_at = datetime.utcnow()
        product.save()
        
        return jsonify({"message": "Product approved successfully"}), 200
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500
