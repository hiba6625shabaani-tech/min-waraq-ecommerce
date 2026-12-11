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
from app import schemas
from app.db_utils import commit_or_raise

router = APIRouter(
    prefix="/product-relations",
    tags=["Product Relations"]
)


@router.post("/occasions")
def add_product_occasion(
    relation: schemas.ProductOccasionCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == relation.ProductID
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    occasion = db.query(Occasion).filter(
        Occasion.OccasionID == relation.OccasionID
    ).first()

    if occasion is None:
        raise HTTPException(
            status_code=404,
            detail="Occasion not found"
        )

    existing_relation = db.query(ProductOccasion).filter(
        ProductOccasion.ProductID == relation.ProductID,
        ProductOccasion.OccasionID == relation.OccasionID
    ).first()

    if existing_relation:
        raise HTTPException(
            status_code=409,
            detail="This product is already linked to this occasion"
        )

    new_relation = ProductOccasion(
        ProductID=relation.ProductID,
        OccasionID=relation.OccasionID
    )

    db.add(new_relation)
    commit_or_raise(db)

    return {
        "message": "Product linked to occasion successfully",
        "ProductID": relation.ProductID,
        "OccasionID": relation.OccasionID
    }


@router.post("/age-groups")
def add_product_age_group(
    relation: schemas.ProductAgeGroupCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == relation.ProductID
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    age_group = db.query(AgeGroup).filter(
        AgeGroup.AgeGroupID == relation.AgeGroupID
    ).first()

    if age_group is None:
        raise HTTPException(
            status_code=404,
            detail="Age group not found"
        )

    existing_relation = db.query(ProductAgeGroup).filter(
        ProductAgeGroup.ProductID == relation.ProductID,
        ProductAgeGroup.AgeGroupID == relation.AgeGroupID
    ).first()

    if existing_relation:
        raise HTTPException(
            status_code=409,
            detail="This product is already linked to this age group"
        )

    new_relation = ProductAgeGroup(
        ProductID=relation.ProductID,
        AgeGroupID=relation.AgeGroupID
    )

    db.add(new_relation)
    commit_or_raise(db)

    return {
        "message": "Product linked to age group successfully",
        "ProductID": relation.ProductID,
        "AgeGroupID": relation.AgeGroupID
    }


@router.get("/occasions/{product_id}")
def get_product_occasions(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    relations = db.query(
        ProductOccasion.ProductID,
        ProductOccasion.OccasionID,
        Occasion.OccasionName
    ).join(
        Occasion,
        ProductOccasion.OccasionID == Occasion.OccasionID
    ).filter(
        ProductOccasion.ProductID == product_id
    ).all()

    return [
        {
            "ProductID": relation.ProductID,
            "OccasionID": relation.OccasionID,
            "OccasionName": relation.OccasionName
        }
        for relation in relations
    ]


@router.get("/age-groups/{product_id}")
def get_product_age_groups(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    relations = db.query(
        ProductAgeGroup.ProductID,
        ProductAgeGroup.AgeGroupID,
        AgeGroup.AgeGroupName
    ).join(
        AgeGroup,
        ProductAgeGroup.AgeGroupID == AgeGroup.AgeGroupID
    ).filter(
        ProductAgeGroup.ProductID == product_id
    ).all()

    return [
        {
            "ProductID": relation.ProductID,
            "AgeGroupID": relation.AgeGroupID,
            "AgeGroupName": relation.AgeGroupName
        }
        for relation in relations
    ]
