from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_current_admin
from app.database import get_db
from app.models import (
    Product,
    Occasion,
    AgeGroup,
    ProductOccasion,
    ProductAgeGroup
)
from app.db_utils import commit_or_raise
from app import schemas
from app.db_utils import commit_or_raise

router = APIRouter(
    prefix="/occasions",
    tags=["Occasions"]
)


@router.get("/", response_model=list[schemas.OccasionResponse])
def get_occasions(db: Session = Depends(get_db)):
    occasions = db.query(Occasion).filter(
        Occasion.IsActive == True
    ).all()

    return occasions


@router.get("/{occasion_id}", response_model=schemas.OccasionResponse)
def get_occasion(occasion_id: int, db: Session = Depends(get_db)):
    occasion = db.query(Occasion).filter(
        Occasion.OccasionID == occasion_id,
        Occasion.IsActive == True
    ).first()

    if occasion is None:
        raise HTTPException(
            status_code=404,
            detail="Occasion not found"
        )

    return occasion


@router.post("/", response_model=schemas.OccasionResponse, status_code=201)
def create_occasion(
    occasion_data: schemas.OccasionCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    new_occasion = Occasion(**occasion_data.model_dump())

    db.add(new_occasion)
    commit_or_raise(db)
    db.refresh(new_occasion)

    return new_occasion


@router.patch("/{occasion_id}", response_model=schemas.OccasionResponse)
def update_occasion(
    occasion_id: int,
    occasion_data: schemas.OccasionUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    occasion = db.query(Occasion).filter(
        Occasion.OccasionID == occasion_id
    ).first()

    if occasion is None:
        raise HTTPException(
            status_code=404,
            detail="Occasion not found"
        )

    update_data = occasion_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(occasion, field, value)

    commit_or_raise(db)
    db.refresh(occasion)

    return occasion


@router.delete("/{occasion_id}")
def delete_occasion(
    occasion_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    occasion = db.query(Occasion).filter(
        Occasion.OccasionID == occasion_id
    ).first()

    if occasion is None:
        raise HTTPException(
            status_code=404,
            detail="Occasion not found"
        )

    occasion.IsActive = False
    commit_or_raise(db)

    return {"message": "Occasion deactivated successfully"}
