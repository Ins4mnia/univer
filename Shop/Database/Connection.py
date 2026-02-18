from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from Models.Users import User
from Models.Catalog import Product
from Models.Order import Order
from Models.Record import Report

DATABASE_URL = "mongodb://localhost:27017"
DATABASE_NAME = "shop_db"

async def init_db():
    client = AsyncIOMotorClient(DATABASE_URL)
    await init_beanie(
        database=client[DATABASE_NAME], 
        document_models=[User, Product, Order, Report]
    )
