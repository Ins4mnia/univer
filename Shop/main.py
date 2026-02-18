from fastapi import FastAPI
from contextlib import asynccontextmanager
from Database.Connection import init_db
from Routes.Users import user_router
from Routes.Catalog import catalog_router
from Routes.Order import order_router
from Routes.Record import report_router
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await init_db()
        print("✅ База данных инициализирована")
    except Exception as e:
        print(f"❌ Ошибка инициализации БД: {e}")
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(catalog_router, prefix="/catalog", tags=["Catalog"])
app.include_router(order_router, prefix="/orders", tags=["Orders"])
app.include_router(report_router, prefix="/reports", tags=["Reports"])

@app.get("/")
async def root():
    return {"message": "Shop API with MongoDB"}

if __name__ == "__main__":
    import uvicorn
    print("🔍 Точка запуска: __name__ == '__main__'")
    print("🚀 Запускаю uvicorn...")
    uvicorn.run(app, host="0.0.0.0", port=8000) 
