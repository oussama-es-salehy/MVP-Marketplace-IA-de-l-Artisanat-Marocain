from datetime import datetime, timedelta
import jwt
from dotenv import load_dotenv
import os
from models import User

load_dotenv()

# ----------------------------------------------
# 🔐 Génération du token JWT
# ----------------------------------------------
def generate_token(user, expires_in_hours=3):
    """Generate a JWT token for a MongoEngine User object"""
    secret = os.getenv("JWT_SECRET_KEY")
    if not secret:
        raise ValueError("JWT_SECRET_KEY not defined in environment variables")

    payload = {
        "user_id": str(user.id),
        "email": user.email,
        "role": user.role,  # ➕ ajoute le rôle directement dans le token
        "exp": datetime.utcnow() + timedelta(hours=expires_in_hours),
        "iat": datetime.utcnow()  # ➕ "issued at" time
    }

    token = jwt.encode(payload, secret, algorithm="HS256")

    # En Python 3.12+, jwt.encode renvoie déjà une string
    if isinstance(token, bytes):
        token = token.decode("utf-8")

    return token


# ----------------------------------------------
# ✅ Vérification du token JWT
# ----------------------------------------------
def verify_token(token):
    """Verify JWT token and return user if valid, else None"""
    try:
        secret = os.getenv("JWT_SECRET_KEY")
        payload = jwt.decode(token, secret, algorithms=["HS256"])

        user = User.objects(id=payload["user_id"]).first()
        if not user:
            return None

        return user  # tu renvoies l'objet MongoEngine complet

    except jwt.ExpiredSignatureError:
        print("❌ Token expiré")
        return None
    except jwt.InvalidTokenError:
        print("❌ Token invalide")
        return None
