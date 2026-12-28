from .database import Base
from sqlalchemy import Column, Integer, String, Float

class Course(Base):
    __tablename__ ="courses"

    id =Column(Integer ,primary_key =True,index=True)
    title =Column(String ,nullable=False)
    description =Column(String, nullable=False)
    instructor =Column(String ,nullable=False)
    price =Column(Float, nullable=False)
    owner_id = Column(Integer, nullable=True)