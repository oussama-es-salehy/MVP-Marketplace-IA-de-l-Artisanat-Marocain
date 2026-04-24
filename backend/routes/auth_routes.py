from flask import Blueprint, jsonify, request, make_response, redirect, url_for
from datetime import datetime
from controllers.auth_controller import register, login, get_current_user, logout
from middlewares.auth_middlewares import auth_required

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register_route():
    return register()

@auth_bp.route('/login', methods=['POST'])
def login_route():
    return login()


@auth_bp.route('/me', methods=['GET'])
@auth_required
def me_route():
    return get_current_user()

@auth_bp.route('/logout', methods=['GET'])
def logout_route():
    response = make_response(redirect(url_for('web.login')))
    response.set_cookie('token', '', expires=0)
    return response


