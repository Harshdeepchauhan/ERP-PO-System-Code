from pydantic import BaseModel
from typing import List

class ProductItem(BaseModel):
    product_id: int
    quantity: int

class PurchaseOrderCreate(BaseModel):
    reference_no: str
    vendor_id: int
    items: List[ProductItem]

class VendorSchema(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class ProductSchema(BaseModel):
    id: int
    name: str
    unit_price: float
    class Config:
        orm_mode = True