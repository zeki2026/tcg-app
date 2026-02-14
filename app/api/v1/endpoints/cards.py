
from fastapi import APIRouter, Depends, UploadFile, File

from app import models, schemas
from app.api import deps
from app.services import card_service, gemini_service

router = APIRouter()


@router.get("/", response_model=list[schemas.Card])
def read_cards(
    current_user: models.User = Depends(deps.get_current_user),
    db: models.Session = Depends(deps.get_db),
):
    """
    Retrieve user's cards.
    """
    return card_service.get_user_cards(db=db, user=current_user)


@router.post("/", response_model=schemas.Card)
def create_card(
    *,
    current_user: models.User = Depends(deps.get_current_user),
    db: models.Session = Depends(deps.get_db),
    card_in: schemas.CardCreate,
):
    """
    Create new card.
    """
    return card_service.create_user_card(
        db=db, card=card_in, user=current_user
    )


@router.post("/identify", response_model=schemas.Card)
async def identify_card(
    current_user: models.User = Depends(deps.get_current_user),
    file: UploadFile = File(...),
):
    """
    Identify card from image.
    """
    return await gemini_service.identify_card_from_image(file=file, user=current_user)
