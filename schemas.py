from pydantic import BaseModel


class ProductCreate(BaseModel):
    sku: str
    name: str
    price: float