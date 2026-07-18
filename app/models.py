from sqlalchemy import Column,Integer,String,Float,Date
from app.database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))

    email = Column(String(100), unique=True)

    password = Column(String(255))


class Sales(Base):

    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)

    product = Column(String(100))
    category = Column(String(100))

    quantity = Column(Integer)
    price = Column(Float)

    total = Column(Float)

    sales_date = Column(Date)