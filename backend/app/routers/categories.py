from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_current_admin
from app.database import get_db
from app.models import Category
from app import schemas
from app.db_utils import commit_or_raise


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.get("/", response_model=list[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).filter(
        Category.IsActive == True
    ).all()

    return categories


@router.get("/{category_id}", response_model=schemas.CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(
        Category.CategoryID == category_id,
        Category.IsActive == True
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return category


@router.post("/", response_model=schemas.CategoryResponse, status_code=201)
def create_category(
    category_data: schemas.CategoryCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    new_category = Category(**category_data.model_dump())

    db.add(new_category)
    commit_or_raise(db)
    db.refresh(new_category)

    return new_category


@router.patch("/{category_id}", response_model=schemas.CategoryResponse)
def update_category(
    category_id: int,
    category_data: schemas.CategoryUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    category = db.query(Category).filter(
        Category.CategoryID == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    update_data = category_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(category, field, value)

    commit_or_raise(db)
    db.refresh(category)

    return category


@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    category = db.query(Category).filter(
        Category.CategoryID == category_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    category.IsActive = False

    commit_or_raise(db)

    return {"message": "Category deactivated successfully"}
