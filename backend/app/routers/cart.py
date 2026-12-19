from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import CartItem, Product, User
from app import schemas
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


def build_cart_response(db: Session, user_id: int):
    cart_items = (
        db.query(CartItem, Product)
        .join(Product, CartItem.ProductID == Product.ProductID)
        .filter(CartItem.UserID == user_id)
        .all()
    )

    items = []
    total_price = Decimal("0.000")
    total_items = 0

    for cart_item, product in cart_items:
        subtotal = product.Price * cart_item.Quantity

        items.append({
            "CartItemID": cart_item.CartItemID,
            "Quantity": cart_item.Quantity,
            "AddedAt": cart_item.AddedAt,
            "Product": {
                "ProductID": product.ProductID,
                "ProductName": product.ProductName,
                "Price": product.Price,
                "StockQuantity": product.StockQuantity,
                "ImageURL": product.ImageURL
            },
            "Subtotal": subtotal
        })

        total_price += subtotal
        total_items += cart_item.Quantity

    return {
        "Items": items,
        "TotalItems": total_items,
        "TotalPrice": total_price
    }


@router.get("/", response_model=schemas.CartResponse)
def get_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return build_cart_response(db, current_user.UserID)


@router.post(
    "/",
    response_model=schemas.CartResponse,
    status_code=status.HTTP_201_CREATED
)
def add_to_cart(
    item_data: schemas.CartItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(
        Product.ProductID == item_data.ProductID
    ).first()

    if not product or not product.IsActive:
        raise HTTPException(
            status_code=404,
            detail="Product not found or inactive"
        )

    existing_item = db.query(CartItem).filter(
        CartItem.UserID == current_user.UserID,
        CartItem.ProductID == item_data.ProductID
    ).first()

    new_quantity = item_data.Quantity

    if existing_item:
        new_quantity += existing_item.Quantity

    if new_quantity > product.StockQuantity:
        raise HTTPException(
            status_code=400,
            detail="Requested quantity exceeds available stock"
        )

    if existing_item:
        existing_item.Quantity = new_quantity
    else:
        new_item = CartItem(
            UserID=current_user.UserID,
            ProductID=item_data.ProductID,
            Quantity=item_data.Quantity
        )
        db.add(new_item)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not update cart. Please try again."
        )

    return build_cart_response(db, current_user.UserID)


@router.patch(
    "/{cart_item_id}",
    response_model=schemas.CartResponse
)
def update_cart_item(
    cart_item_id: int,
    item_data: schemas.CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart_item = db.query(CartItem).filter(
        CartItem.CartItemID == cart_item_id,
        CartItem.UserID == current_user.UserID
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    product = db.query(Product).filter(
        Product.ProductID == cart_item.ProductID
    ).first()

    if not product or not product.IsActive:
        raise HTTPException(
            status_code=404,
            detail="Product not found or inactive"
        )

    if item_data.Quantity > product.StockQuantity:
        raise HTTPException(
            status_code=400,
            detail="Requested quantity exceeds available stock"
        )

    cart_item.Quantity = item_data.Quantity
    db.commit()

    return build_cart_response(db, current_user.UserID)


@router.delete(
    "/{cart_item_id}",
    response_model=schemas.CartResponse
)
def remove_cart_item(
    cart_item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart_item = db.query(CartItem).filter(
        CartItem.CartItemID == cart_item_id,
        CartItem.UserID == current_user.UserID
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    db.delete(cart_item)
    db.commit()

    return build_cart_response(db, current_user.UserID)
