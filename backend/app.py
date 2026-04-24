from flask import Flask
from routes.auth_routes import auth_bp
from routes.products_routes import products_bp 
from routes.chat_routes import chat_bp 
from routes.orders_routes import orders_bp
from dotenv import load_dotenv

import os

load_dotenv()   

app = Flask(__name__)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(products_bp, url_prefix='/products')
app.register_blueprint(chat_bp , url_prefix='/chat')
app.register_blueprint(orders_bp, url_prefix='/orders')



if __name__ == '__main__':
    port = int(os.getenv("PORT", 8080))
    print(f"Starting Flask app on port {port} (JSON Storage)")
    app.run(host="0.0.0.0", debug=True, port=port)