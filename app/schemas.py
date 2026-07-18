from pydantic import BaseModel
from datetime import date

# -------------------------
# User Schemas
# -------------------------

class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


# -------------------------
# Sales Schemas
# -------------------------

class SalesCreate(BaseModel):
    product: str
    category: str
    quantity: int
    price: float
    sales_date: date


class SalesResponse(SalesCreate):
    id: int
    total: float

    class Config:
        from_attributes = True   # Use orm_mode=True if using Pydantic v1