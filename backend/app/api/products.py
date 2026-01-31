from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.product import ProductCreate, ProductResponse
from app.crud.product import create_product, get_all_products

router = APIRouter(prefix="/products", tags=["Products"])
@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(db, product)
@router.get(
    "",
    response_model=list[ProductResponse]
)
def list_products(db: Session = Depends(get_db)):
    return get_all_products(db)
