
from pydantic import BaseModel

class CardBase(BaseModel):
    name: str
    game: str
    grade: str
    purchase_price: float
    market_price: float

class CardCreate(CardBase):
    pass

class Card(CardBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True
