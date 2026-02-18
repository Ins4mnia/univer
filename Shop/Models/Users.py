from pydantic import BaseModel, EmailStr
from typing import Optional
from beanie import Document

class User(Document):
    name: str
    email: EmailStr
    password: str
    role: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Тагиров Динислам",
                "email": "i@example.com",
                "password": "password",
                "role": "администратор"
            }
        }
    
    class Settings:
        name = "users"
