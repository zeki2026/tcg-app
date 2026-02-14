
from pydantic import BaseModel

class ShopBase(BaseModel):
    price: float

class ShopCreate(ShopBase):
    card_id: int

class Shop(ShopBase):
    id: int
    card_id: int
    is_sold: bool

    class Config:
        orm_mode = True
