from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer,Float,String

Base = declarative_base()

# Creates a base class for all ORM models.

# SQLAlchemy uses this to:
# --Track tables
# --Generate schema
# --Map Python classes → DB tables

class Product(Base):


    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(255))
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
