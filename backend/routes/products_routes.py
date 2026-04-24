from flask import Blueprint
from controllers.products_controllers import (
    get_all_products,
    create_product,
    get_product,
    update_product,
    delete_product
)
from middlewares.auth_middlewares import auth_required, admin_required

# Blueprint for Product routes
products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
@auth_required
def products():
    """Get all products (admin only)"""
    return get_all_products()

@products_bp.route('/', methods=['POST'])
@auth_required
@admin_required
def create_product_route():
    """Create a new product"""
    return create_product()

@products_bp.route('/<string:product_id>', methods=['GET'])
@auth_required
def get_product_route(product_id):
    """Get product details by ID"""
    return get_product(product_id)

@products_bp.route('/<string:product_id>', methods=['PUT'])
@auth_required
@admin_required
def update_product_route(product_id):
    """Update product details by ID"""
    return update_product(product_id)

@products_bp.route('/<string:product_id>', methods=['DELETE'])
@auth_required
@admin_required
def delete_product_route(product_id):
    """Delete product by ID"""
    return delete_product(product_id)

@products_bp.route('/<string:product_id>/approve', methods=['PUT'])
@auth_required
@admin_required
def approve_product_route(product_id):
    """Approve a product"""
    from controllers.products_controllers import approve_product
    return approve_product(product_id)
