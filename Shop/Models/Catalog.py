from pydantic import BaseModel
from typing import Optional
from beanie import Document

class Product(Document):
    name: str
    description: str
    category: str
    price: int
    brand: str
    count: int
    features: Optional[str] = None
    status: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "iPhone 15 Pro",
                "description": "Смартфон Apple",
                "category": "smartphone",
                "price": 99990,
                "brand": "Apple",
                "count": 50,
                "features": "256GB, Титан",
                "status": "active"
            }
        }
    
    class Settings:
        name = "products"
