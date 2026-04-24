from flask import jsonify, request
from models.orders import Order, OrderItem
from models.products import Product
from datetime import datetime

def create_order():
    try:
        data = request.get_json()
        user = getattr(request, 'current_user', None)
        
        if not user:
            return jsonify({"message": "User not authenticated"}), 401
            
        items = data.get('items', [])
        if not items:
            return jsonify({"message": "Order must contain items"}), 400
            
        total_price = 0.0
        order_items_objs = []
        
        # We generate an ID for the order beforehand to link items
        order = Order(user_id=user)
        
        for item in items:
            product = Product.objects(id=item.get('product_id')).first()
            if not product:
                return jsonify({"message": f"Product {item.get('product_id')} not found"}), 404
                
            qty = item.get('quantity', 1)
            price = product.price * qty
            total_price += price
            
            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=qty,
                price=price
            )
            order_items_objs.append(order_item)
            
        order.total_price = total_price
        order.save()
        
        for item in order_items_objs:
            item.save()
            
        return jsonify({"message": "Order created successfully", "order_id": order.id}), 201
        
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500

def get_user_orders():
    try:
        user = getattr(request, 'current_user', None)
        if not user:
            return jsonify({"message": "User not authenticated"}), 401
            
        orders = Order.objects(user_id=user)
        
        orders_list = []
        for o in orders:
            items = OrderItem.objects(order_id=o.id)
            items_list = [{"product_id": i.product_id, "quantity": i.quantity, "price": i.price} for i in items]
            
            orders_list.append({
                "id": o.id,
                "total_price": o.total_price,
                "status": o.status,
                "created_at": o.created_at,
                "items": items_list
            })
            
        return jsonify({"orders": orders_list}), 200
        
    except Exception as e:
        return jsonify({"message": "Error", "error": str(e)}), 500

def get_artisan_orders():
    # In a real scenario, we would filter orders containing products created by the artisan
    return jsonify({"message": "Not implemented yet for MVP"}), 501
