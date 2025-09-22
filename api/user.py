from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import Annotated
from database.connection import db   

router = APIRouter()

class User(BaseModel):
    userid: Annotated[str, Field(description="The ID of the user")]
    name: Annotated[str, Field(description="The name of the user")]
    email: EmailStr = Field(..., description="The email of the user")

@router.post("/create")
async def create_user(userdata: User):
    user_dict = userdata.dict()

    if db.users.find_one({"email": user_dict["email"]}):
        return {"message": "User already exists"}

    result = db.users.insert_one(user_dict)

    return {"message": "User created successfully", "id": str(result.inserted_id)}
