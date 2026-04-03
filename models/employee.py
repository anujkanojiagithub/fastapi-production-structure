from sqlalchemy import Column, String, Integer
from core.database import base

class Employee(base):
    __tablename__ = "emp"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, index=True)
    designation = Column(String, nullable=True)
