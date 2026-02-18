from fastapi import APIRouter, HTTPException, status
from Models.Users import User
from typing import List

user_router = APIRouter()

@user_router.post("/")
async def create_user(user: User) -> dict:
    await user.create()
    return {"message": "User created successfully"}

@user_router.get("/", response_model=List[User])
async def get_all_users() -> List[User]:
    users = await User.find_all().to_list()
    return users

@user_router.get("/{id}", response_model=User)
async def get_user(id: str) -> User:
    user = await User.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.put("/{id}")
async def update_user(id: str, user_data: User) -> dict:
    user = await User.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    await user.update({"$set": user_data.dict(exclude_unset=True)})
    return {"message": "User updated successfully"}

@user_router.delete("/{id}")
async def delete_user(id: str) -> dict:
    user = await User.get(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    await user.delete()
    return {"message": "User deleted successfully"}

@user_router.delete("/")
async def delete_all_users() -> dict:
    await User.delete_all()
    return {"message": "All users deleted successfully"}
