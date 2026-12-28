# to validate the incoming data
from pydantic import BaseModel,EmailStr,Field

class UserCreate(BaseModel):
    name:str=Field(min_length=2,max_length=100)
    email:EmailStr
    password:str=Field(min_length=8)

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class CourseCreate(BaseModel):
    title :str =Field(min_length=3,max_length=100)
    description :str =Field(min_length=10)
    instructor :str =Field(min_length=2)
    price:float =Field(ge=0)