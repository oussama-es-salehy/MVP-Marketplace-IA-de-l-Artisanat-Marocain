from utils.json_db import BaseModel
from datetime import datetime

class Product(BaseModel):
    """Product model using JSON storage"""
    _collection = 'products'

    def __init__(self, **kwargs):
        # Default values
        if 'status' not in kwargs:
            kwargs['status'] = "available"
        if 'stock' not in kwargs:
            kwargs['stock'] = 0
        if 'description' not in kwargs:
            kwargs['description'] = ""
        if 'name' not in kwargs:
            kwargs['name'] = "Unknown Product"
        if 'category' not in kwargs:
            kwargs['category'] = "General"
        if 'price' not in kwargs:
            kwargs['price'] = 0.0
        super().__init__(**kwargs)
