from fastapi import APIRouter, HTTPException, status
from Models.Catalog import Product
from typing import List

catalog_router = APIRouter()

@catalog_router.post("/")
async def create_product(product: Product) -> dict:
    await product.create()
    return {"message": "Product created successfully"}

@catalog_router.get("/", response_model=List[Product])
async def get_all_products() -> List[Product]:
    products = await Product.find_all().to_list()
    return products

@catalog_router.get("/{id}", response_model=Product)
async def get_product(id: str) -> Product:
    product = await Product.get(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@catalog_router.put("/{id}")
async def update_product(id: str, product_data: Product) -> dict:
    product = await Product.get(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await product.update({"$set": product_data.dict(exclude_unset=True)})
    return {"message": "Product updated successfully"}

@catalog_router.delete("/{id}")
async def delete_product(id: str) -> dict:
    product = await Product.get(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await product.delete()
    return {"message": "Product deleted successfully"}

@catalog_router.delete("/")
async def delete_all_products() -> dict:
    await Product.delete_all()
    return {"message": "All products deleted successfully"}
