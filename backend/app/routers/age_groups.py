from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import AgeGroup, ProductAgeGroup
from app.database import get_db
from app import schemas
from app.dependencies import get_current_admin
from app.db_utils import commit_or_raise

router = APIRouter(
    prefix="/age-groups",
    tags=["Age Groups"]
)


@router.get("/", response_model=list[schemas.AgeGroupResponse])
def get_age_groups(db: Session = Depends(get_db)):
    age_groups = db.query(AgeGroup).all()

    return age_groups


@router.get("/{age_group_id}", response_model=schemas.AgeGroupResponse)
def get_age_group(age_group_id: int, db: Session = Depends(get_db)):
    age_group = db.query(AgeGroup).filter(
        AgeGroup.AgeGroupID == age_group_id
    ).first()

    if age_group is None:
        raise HTTPException(
            status_code=404,
            detail="Age group not found"
        )

    return age_group


@router.post("/", response_model=schemas.AgeGroupResponse, status_code=201)
def create_age_group(
    age_group_data: schemas.AgeGroupCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    new_age_group = AgeGroup(**age_group_data.model_dump())

    db.add(new_age_group)
    commit_or_raise(db)
    db.refresh(new_age_group)

    return new_age_group


@router.patch("/{age_group_id}", response_model=schemas.AgeGroupResponse)
def update_age_group(
    age_group_id: int,
    age_group_data: schemas.AgeGroupUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    age_group = db.query(AgeGroup).filter(
        AgeGroup.AgeGroupID == age_group_id
    ).first()

    if age_group is None:
        raise HTTPException(
            status_code=404,
            detail="Age group not found"
        )

    update_data = age_group_data.model_dump(exclude_unset=True)

    new_min_age = update_data.get("MinAge", age_group.MinAge)
    new_max_age = update_data.get("MaxAge", age_group.MaxAge)

    if new_max_age is not None and new_min_age is None:
        raise HTTPException(
            status_code=422,
            detail="MinAge is required when MaxAge is provided"
        )

    if (
        new_min_age is not None
        and new_max_age is not None
        and new_max_age < new_min_age
    ):
        raise HTTPException(
            status_code=422,
            detail="MaxAge must be greater than or equal to MinAge"
        )

    for field, value in update_data.items():
        setattr(age_group, field, value)

    commit_or_raise(db)
    db.refresh(age_group)

    return age_group


@router.delete("/{age_group_id}")
def delete_age_group(
    age_group_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    age_group = db.query(AgeGroup).filter(
        AgeGroup.AgeGroupID == age_group_id
    ).first()

    if age_group is None:
        raise HTTPException(
            status_code=404,
            detail="Age group not found"
        )

    linked_product = db.query(ProductAgeGroup).filter(
        ProductAgeGroup.AgeGroupID == age_group_id
    ).first()

    if linked_product is not None:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete age group because it is linked to products"
        )

    db.delete(age_group)
    commit_or_raise(db)

    return {"message": "Age group deleted successfully"}
