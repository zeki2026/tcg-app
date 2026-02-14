
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.api import deps

router = APIRouter()


@router.post("/")
def list_card_for_sale(
    *,
    db: Session = Depends(deps.get_db),
    shop_in: schemas.ShopCreate,
    current_user: models.User = Depends(deps.get_current_user),
):
    """
    List a card for sale.
    """
    # You would add logic here to ensure the user owns the card
    # and that it's not already for sale.
    db_shop = models.Shop(**shop_in.dict(), owner_id=current_user.id)
    db.add(db_shop)
    db.commit()
    db.refresh(db_shop)
    return db_shop
