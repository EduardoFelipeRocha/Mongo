from pydantic import BaseModel, Field
from typing import Optional
from bson import ObjectId

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: str

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None

class UserResponse(UserBase):
    id: ObjectId = Field(alias="_id")
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}