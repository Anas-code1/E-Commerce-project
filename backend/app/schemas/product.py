from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime


class ProductBase(BaseModel):
    name: str
    description: str | None = None
    price: Decimal
    stock: int


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
