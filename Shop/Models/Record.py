from pydantic import BaseModel
from typing import Optional
from beanie import Document

class Report(Document):
    name: str
    user_id: str  
    type: str 
    date: str
    link: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Отчет по продажам за январь",
                "user_id": "1",
                "type": "Продажи",
                "date": "2025-01-30",
                "link": "/reports/sales_january_2024.pdf"
            }
        }
    
    class Settings:
        name = "reports"
