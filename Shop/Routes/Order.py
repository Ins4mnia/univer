from fastapi import APIRouter, HTTPException, status
from Models.Order import Order
from typing import List

order_router = APIRouter()

@order_router.post("/")
async def create_order(order: Order) -> dict:
    await order.create()
    return {"message": "Order created successfully"}

@order_router.get("/", response_model=List[Order])
async def get_all_orders() -> List[Order]:
    orders = await Order.find_all().to_list()
    return orders

@order_router.get("/{id}", response_model=Order)
async def get_order(id: str) -> Order:
    order = await Order.get(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@order_router.put("/{id}")
async def update_order(id: str, order_data: Order) -> dict:
    order = await Order.get(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await order.update({"$set": order_data.dict(exclude_unset=True)})
    return {"message": "Order updated successfully"}

@order_router.delete("/{id}")
async def delete_order(id: str) -> dict:
    order = await Order.get(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await order.delete()
    return {"message": "Order deleted successfully"}

@order_router.delete("/")
async def delete_all_orders() -> dict:
    await Order.delete_all()
    return {"message": "All orders deleted successfully"}
