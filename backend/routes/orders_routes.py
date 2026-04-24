from flask import Blueprint
from controllers.orders_controllers import create_order, get_user_orders, get_artisan_orders
from middlewares.auth_middlewares import auth_required

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/', methods=['POST'])
@auth_required
def create_order_route():
    return create_order()

@orders_bp.route('/user', methods=['GET'])
@auth_required
def get_user_orders_route():
    return get_user_orders()

@orders_bp.route('/artisan', methods=['GET'])
@auth_required
def get_artisan_orders_route():
    return get_artisan_orders()
