from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class CourseCreate(BaseModel):
    title :str =Field(min_length=3,max_length=100)
    description :str =Field(min_length=10)
    instructor :str =Field(min_length=2)
    price:float =Field(ge=0)