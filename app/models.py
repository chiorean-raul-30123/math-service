from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True, index=True)
    operation = Column(String)
    input = Column(String)
    result = Column(Float)
