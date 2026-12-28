from pydantic import BaseModel, EmailStr, Field
from typing import Literal
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserRoleUpdate(BaseModel):
    role: Literal["student", "instructor"]