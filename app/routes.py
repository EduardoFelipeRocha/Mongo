from fastapi import APIRouter, HTTPException, Depends, status, Body
from pymongo.collection import Collection
from bson import ObjectId
from typing import List

from .db import get_user_collection as get_db_collection
from .models import UserCreate as CreateUserSchema, UserUpdate as UpdateUserSchema, UserResponse as UserOutSchema

router = APIRouter()

@router.post("/", response_model=UserOutSchema, status_code=status.HTTP_201_CREATED)
async def add_user(payload: CreateUserSchema, db: Collection = Depends(get_db_collection)):
    data = payload.model_dump()
    if db.find_one({"email": data["email"]}):
        raise HTTPException(status_code=409, detail="Email already registered")
    insert_result = db.insert_one(data)
    new_user = db.find_one({"_id": insert_result.inserted_id})
    return new_user

@router.get("/", response_model=List[UserOutSchema])
async def fetch_users(db: Collection = Depends(get_db_collection)):
    return list(db.find())

@router.get("/{pk}", response_model=UserOutSchema)
async def fetch_user_by_id(pk: str, db: Collection = Depends(get_db_collection)):
    if not ObjectId.is_valid(pk):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    user_obj = db.find_one({"_id": ObjectId(pk)})
    if user_obj:
        return user_obj
    raise HTTPException(status_code=404, detail=f"User {pk} not found")

@router.put("/{pk}", response_model=UserOutSchema)
async def modify_user(pk: str, update_payload: UpdateUserSchema, db: Collection = Depends(get_db_collection)):
    if not ObjectId.is_valid(pk):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    update_fields = update_payload.model_dump(exclude_unset=True)
    if not update_fields:
        raise HTTPException(status_code=400, detail="No update data provided")
    update_result = db.update_one({"_id": ObjectId(pk)}, {"$set": update_fields})
    if update_result.matched_count == 0:
        raise HTTPException(status_code=404, detail=f"User {pk} not found")
    updated_obj = db.find_one({"_id": ObjectId(pk)})
    return updated_obj

@router.delete("/{pk}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_user(pk: str, db: Collection = Depends(get_db_collection)):
    if not ObjectId.is_valid(pk):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    delete_result = db.delete_one({"_id": ObjectId(pk)})
    if delete_result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=f"User {pk} not found")
    return