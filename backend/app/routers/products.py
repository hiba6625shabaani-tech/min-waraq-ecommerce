from pathlib import Path
from uuid import uuid4
from PIL import Image
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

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
    prefix="/products",
    tags=["Products"]
)


@router.get("/", response_model=list[schemas.ProductResponse])
def get_products(db: Session = Depends(get_db)):
    products = db.query(Product).filter(
        Product.IsActive == True
    ).all()

    return products


@router.get("/{product_id}", response_model=schemas.ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.get("/{product_id}/occasions", response_model=list[schemas.OccasionResponse])
def get_product_occasions(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    occasions = db.query(Occasion).join(
        ProductOccasion,
        Occasion.OccasionID == ProductOccasion.OccasionID
    ).filter(
        ProductOccasion.ProductID == product_id,
        Occasion.IsActive == True
    ).all()

    return occasions


@router.post(
    "/{product_id}/occasions/{occasion_id}",
    status_code=201
)
def add_product_occasion(
    product_id: int,
    occasion_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    occasion = db.query(Occasion).filter(
        Occasion.OccasionID == occasion_id,
        Occasion.IsActive == True
    ).first()

    if occasion is None:
        raise HTTPException(
            status_code=404,
            detail="Occasion not found"
        )

    existing_link = db.query(ProductOccasion).filter(
        ProductOccasion.ProductID == product_id,
        ProductOccasion.OccasionID == occasion_id
    ).first()

    if existing_link:
        raise HTTPException(
            status_code=409,
            detail="This occasion is already linked to the product"
        )

    db.add(
        ProductOccasion(
            ProductID=product_id,
            OccasionID=occasion_id
        )
    )

    commit_or_raise(db)

    return {"message": "Occasion linked to product successfully"}


@router.delete(
    "/{product_id}/occasions/{occasion_id}"
)
def remove_product_occasion(
    product_id: int,
    occasion_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    link = db.query(ProductOccasion).filter(
        ProductOccasion.ProductID == product_id,
        ProductOccasion.OccasionID == occasion_id
    ).first()

    if link is None:
        raise HTTPException(
            status_code=404,
            detail="Product occasion link not found"
        )

    db.delete(link)
    commit_or_raise(db)

    return {"message": "Occasion unlinked from product successfully"}


@router.post("/{product_id}/image", response_model=schemas.ProductResponse)
async def upload_product_image(
    product_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    allowed_types = {
        "image/jpeg": "JPEG",
        "image/png": "PNG",
        "image/webp": "WEBP"
    }

    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, PNG and WEBP images are allowed"
        )

    file_content = await image.read(5 * 1024 * 1024 + 1)

    if len(file_content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Image size must not exceed 5 MB"
        )

    try:
        from io import BytesIO

        img = Image.open(BytesIO(file_content))
        img.verify()

        img = Image.open(BytesIO(file_content))

        if img.format not in allowed_types.values():
            raise ValueError("Unsupported image format")

        output = BytesIO()

        if img.format == "PNG":
            img.save(output, format="PNG", optimize=True)
            extension = ".png"

        elif img.format == "JPEG":
            if img.mode not in ("RGB", "L"):
                img = img.convert("RGB")

            img.save(output, format="JPEG", quality=90, optimize=True)
            extension = ".jpg"

        else:
            img.save(output, format="WEBP", quality=90)
            extension = ".webp"

        file_content = output.getvalue()

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image file"
        )

    image_directory = (
        Path(__file__).resolve().parent.parent
        / "static"
        / "images"
        / "products"
    )

    image_directory.mkdir(parents=True, exist_ok=True)

    filename = f"{uuid4().hex}{extension}"
    image_path = image_directory / filename

    try:
        image_path.write_bytes(file_content)

        product.ImageURL = f"/static/images/products/{filename}"

        db.commit()
        db.refresh(product)

        return product

    except (SQLAlchemyError, OSError):
        db.rollback()

        try:
            if image_path.exists():
                image_path.unlink()
        except OSError:
            pass

        raise HTTPException(
            status_code=500,
            detail="Failed to upload product image"
        )


@router.post("/", response_model=schemas.ProductResponse, status_code=201)
def create_product(
    product_data: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    try:
        new_product = Product(**product_data.model_dump())

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return new_product

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Product already exists or violates database constraints"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while creating product"
        )


@router.patch("/{product_id}", response_model=schemas.ProductResponse)
def update_product(
    product_id: int,
    product_data: schemas.ProductUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    try:
        product = db.query(Product).filter(
            Product.ProductID == product_id
        ).first()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        update_data = product_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(product, field, value)

        db.commit()
        db.refresh(product)

        return product

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Product update violates database constraints"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while updating product"
        )


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    try:
        product = db.query(Product).filter(
            Product.ProductID == product_id
        ).first()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        product.IsActive = False

        db.commit()

        return {"message": "Product deactivated successfully"}

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database error while deactivating product"
        )


@router.get("/{product_id}/age-groups", response_model=list[schemas.AgeGroupResponse])
def get_product_age_groups(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    age_groups = db.query(AgeGroup).join(
        ProductAgeGroup,
        AgeGroup.AgeGroupID == ProductAgeGroup.AgeGroupID
    ).filter(
        ProductAgeGroup.ProductID == product_id
    ).all()

    return age_groups


@router.post(
    "/{product_id}/age-groups/{age_group_id}",
    status_code=201
)
def add_product_age_group(
    product_id: int,
    age_group_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    age_group = db.query(AgeGroup).filter(
        AgeGroup.AgeGroupID == age_group_id
    ).first()

    if age_group is None:
        raise HTTPException(
            status_code=404,
            detail="Age group not found"
        )

    existing_link = db.query(ProductAgeGroup).filter(
        ProductAgeGroup.ProductID == product_id,
        ProductAgeGroup.AgeGroupID == age_group_id
    ).first()

    if existing_link:
        raise HTTPException(
            status_code=409,
            detail="This age group is already linked to the product"
        )

    db.add(
        ProductAgeGroup(
            ProductID=product_id,
            AgeGroupID=age_group_id
        )
    )

    commit_or_raise(db)

    return {"message": "Age group linked to product successfully"}


@router.delete(
    "/{product_id}/age-groups/{age_group_id}"
)
def remove_product_age_group(
    product_id: int,
    age_group_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.ProductID == product_id,
        Product.IsActive == True
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    link = db.query(ProductAgeGroup).filter(
        ProductAgeGroup.ProductID == product_id,
        ProductAgeGroup.AgeGroupID == age_group_id
    ).first()

    if link is None:
        raise HTTPException(
            status_code=404,
            detail="Product age group link not found"
        )

    db.delete(link)
    commit_or_raise(db)

    return {"message": "Age group unlinked from product successfully"}
