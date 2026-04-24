from utils.json_db import BaseModel

class Order(BaseModel):
    _collection = 'orders'

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not hasattr(self, 'user_id'):
            self.user_id = None
        if not hasattr(self, 'total_price'):
            self.total_price = 0.0
        if not hasattr(self, 'status'):
            self.status = "pending" # pending, completed, cancelled

class OrderItem(BaseModel):
    _collection = 'order_items'

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not hasattr(self, 'order_id'):
            self.order_id = None
        if not hasattr(self, 'product_id'):
            self.product_id = None
        if not hasattr(self, 'quantity'):
            self.quantity = 1
        if not hasattr(self, 'price'):
            self.price = 0.0
