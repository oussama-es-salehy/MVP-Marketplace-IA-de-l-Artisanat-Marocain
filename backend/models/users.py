from utils.json_db import BaseModel
from datetime import datetime
import bcrypt

class User(BaseModel):
    """User model using JSON storage"""
    _collection = 'users'
    
    def __init__(self, **kwargs):
        # Default values for fields if not provided
        if 'role' not in kwargs:
            kwargs['role'] = 'user'
        if 'is_active' not in kwargs:
            kwargs['is_active'] = True
        super().__init__(**kwargs)
    
    # Helper methods for password handling
    def set_password(self, password: str):
        """Hash and set user password"""
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password: str) -> bool:
        """Verify password against stored hash"""
        if not hasattr(self, 'password_hash'):
            return False
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))