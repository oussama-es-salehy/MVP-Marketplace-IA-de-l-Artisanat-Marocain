from flask import Blueprint
from controllers.chat_controller import chat_with_tools
from middlewares.auth_middlewares import auth_required

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/", methods=["POST"])
@auth_required
def chat_route():
    return chat_with_tools()
