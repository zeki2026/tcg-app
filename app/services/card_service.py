
from sqlalchemy.orm import Session

from app import models, schemas


def get_user_cards(db: Session, user: models.User):
    return db.query(models.Card).filter(models.Card.owner_id == user.id).all()

def create_user_card(db: Session, card: schemas.CardCreate, user: models.User):
    db_card = models.Card(**card.dict(), owner_id=user.id)
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card
