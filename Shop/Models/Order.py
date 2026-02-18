from pydantic import BaseModel
from typing import List
from beanie import Document

class OrderProduct(BaseModel):
    product_id: str
    quantity: int
    price_at_order: int

class Order(Document):
    user_id: str
    status: str
    sum: int
    address: str
    date: str
    products: List[OrderProduct] = []
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "12",
                "status": "Выполнен",
                "sum": 299990,
                "address": "Уфа, ул. Мира, 10",
                "date": "2025-01-15",
                "products": [
                    {"product_id": "507", "quantity": 1, "price_at_order": 9990},
                    {"product_id": "50013", "quantity": 2, "price_at_order": 99995}
                ]
            }
        }
    
    class Settings:
        name = "orders"
