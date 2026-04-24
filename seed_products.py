from models import User, Product
import sys
import os

sys.path.append(os.getcwd())

def seed_products():
    print("Seeding 10 products...")
    
    # Get the admin user to associate products with
    admin = User.objects(username="admin").first()
    if not admin:
        print("Admin user not found. Please run create_admin.py first.")
        return

    products_data = [
        {"name": "Laptop Pro 15", "category": "Electronics", "price": 1200.0, "stock": 10},
        {"name": "Smartphone X", "category": "Electronics", "price": 800.0, "stock": 25},
        {"name": "Wireless Headphones", "category": "Accessories", "price": 150.0, "stock": 50},
        {"name": "Office Chair", "category": "Furniture", "price": 200.0, "stock": 15},
        {"name": "Mechanical Keyboard", "category": "Accessories", "price": 120.0, "stock": 30},
        {"name": "Monitor 27 inch", "category": "Electronics", "price": 300.0, "stock": 12},
        {"name": "USB-C Hub", "category": "Accessories", "price": 45.0, "stock": 100},
        {"name": "Desk Lamp", "category": "Furniture", "price": 35.0, "stock": 40},
        {"name": "Coffee Maker", "category": "Appliances", "price": 80.0, "stock": 20},
        {"name": "Backpack", "category": "Accessories", "price": 60.0, "stock": 60}
    ]

    for data in products_data:
        product = Product(
            name=data["name"],
            category=data["category"],
            price=data["price"],
            stock=data["stock"],
            created_by=admin.id
        )
        product.save()
        print(f"Added: {product.name}")

    print("Successfully seeded 10 products!")

if __name__ == "__main__":
    seed_products()
