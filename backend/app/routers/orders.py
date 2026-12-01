from decimal import Decimal
from datetime import datetime, timezone
import secrets
from sqlalchemy.orm import Session, selectinload

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import update
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app import models, schemas
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


def utc_now_naive():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def generate_order_number():
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    random_code = secrets.token_hex(8).upper()

    return f"MW-{timestamp}-{random_code}"


def get_shipping_address(db: Session, user_id: int, order_data: schemas.OrderCreate):
    if order_data.AddressID is not None:
        address = db.query(models.Address).filter(
            models.Address.AddressID == order_data.AddressID,
            models.Address.UserID == user_id
        ).first()

        if not address:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Address not found"
            )

        return {
            "AddressID": address.AddressID,
            "ShippingCity": address.City,
            "ShippingDistrict": address.District,
            "ShippingStreet": address.Street,
            "ShippingDetails": " - ".join(
                value for value in [
                    address.BuildingDetails,
                    address.AdditionalNotes
                ]
                if value
            ) or None
        }

    return {
        "AddressID": None,
        "ShippingCity": order_data.ShippingCity,
        "ShippingDistrict": order_data.ShippingDistrict,
        "ShippingStreet": order_data.ShippingStreet,
        "ShippingDetails": order_data.ShippingDetails
    }


def get_validated_cart(db: Session, user_id: int):
    cart_items = (
        db.query(models.CartItem, models.Product)
        .join(
            models.Product,
            models.CartItem.ProductID == models.Product.ProductID
        )
        .filter(models.CartItem.UserID == user_id)
        .all()
    )

    if not cart_items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Your cart is empty"
        )

    total_amount = Decimal("0.000")

    for cart_item, product in cart_items:

        if not product.IsActive:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product '{product.ProductName}' is no longer available"
            )

        if cart_item.Quantity <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid quantity for '{product.ProductName}'"
            )

        if cart_item.Quantity > product.StockQuantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for '{product.ProductName}'"
            )

        total_amount += product.Price * cart_item.Quantity

    return cart_items, total_amount


def create_order_record(
    db: Session,
    user_id: int,
    order_data: schemas.OrderCreate,
    shipping_address: dict,
    total_amount: Decimal
):
    order = models.Order(
        UserID=user_id,
        AddressID=shipping_address["AddressID"],
        OrderNumber=generate_order_number(),
        OrderStatus="Pending",
        PaymentMethod=order_data.PaymentMethod,
        TotalAmount=total_amount,
        ShippingFullName=order_data.ShippingFullName,
        ShippingPhone=order_data.ShippingPhone,
        ShippingCity=shipping_address["ShippingCity"],
        ShippingDistrict=shipping_address["ShippingDistrict"],
        ShippingStreet=shipping_address["ShippingStreet"],
        ShippingDetails=shipping_address["ShippingDetails"],
        CustomerNotes=order_data.CustomerNotes
    )

    db.add(order)
    db.flush()

    return order


def create_order_items(db: Session, order_id: int, cart_items: list):
    order_items = []

    for cart_item, product in cart_items:
        order_item = models.OrderItem(
            OrderID=order_id,
            ProductID=product.ProductID,
            ProductName=product.ProductName,
            SKU=product.SKU,
            Quantity=cart_item.Quantity,
            UnitPrice=product.Price
        )

        order_items.append(order_item)

    db.add_all(order_items)
    db.flush()

    return order_items


def create_order_status_history(
    db: Session,
    order_id: int,
    user_id: int
):
    history = models.OrderStatusHistory(
        OrderID=order_id,
        OldStatus=None,
        NewStatus="Pending",
        ChangedByUserID=user_id,
        ChangeNote="Order created"
    )

    db.add(history)
    db.flush()

    return history


def process_payment(
    db: Session,
    order: models.Order,
    user_id: int
):
    payment_method = order.PaymentMethod
    total_amount = order.TotalAmount

    if payment_method == "CashOnDelivery":
        payment = models.Payment(
            OrderID=order.OrderID,
            PaymentMethod="CashOnDelivery",
            PaymentStatus="Pending",
            Amount=total_amount
        )

    elif payment_method == "Wallet":

        result = db.execute(
            update(models.Wallet)
            .where(
                models.Wallet.UserID == user_id,
                models.Wallet.IsActive == True,
                models.Wallet.Balance >= total_amount
            )
            .values(
                Balance=models.Wallet.Balance - total_amount,
                UpdatedAt=utc_now_naive()
            )
            .execution_options(synchronize_session=False)
        )

        if result.rowcount != 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Wallet not found, inactive, or insufficient balance"
            )

        wallet = db.query(models.Wallet).filter(
            models.Wallet.UserID == user_id,
            models.Wallet.IsActive == True
        ).populate_existing().first()

        if not wallet:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Wallet not found or inactive"
            )

        transaction = models.WalletTransaction(
            WalletID=wallet.WalletID,
            OrderID=order.OrderID,
            TransactionType="Debit",
            Amount=total_amount,
            Description=f"Payment for order {order.OrderNumber}"
        )

        db.add(transaction)

        payment = models.Payment(
            OrderID=order.OrderID,
            PaymentMethod="Wallet",
            PaymentStatus="Paid",
            Amount=total_amount,
            PaidAt=utc_now_naive()
        )

    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported payment method"
        )

    db.add(payment)
    db.flush()

    return payment


def deduct_product_stock(db: Session, cart_items: list):
    for cart_item, product in cart_items:

        result = db.execute(
            update(models.Product)
            .where(
                models.Product.ProductID == product.ProductID,
                models.Product.IsActive == True,
                models.Product.StockQuantity >= cart_item.Quantity
            )
            .values(
                StockQuantity=(
                    models.Product.StockQuantity - cart_item.Quantity
                )
            )
            .execution_options(synchronize_session=False)
        )

        if result.rowcount != 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    f"Insufficient stock or unavailable product: "
                    f"{product.ProductName}"
                )
            )

    db.flush()


def clear_user_cart(db: Session, user_id: int):
    db.query(models.CartItem).filter(
        models.CartItem.UserID == user_id
    ).delete(synchronize_session=False)

    db.flush()


@router.get(
    "/",
    response_model=list[schemas.OrderResponse]
)
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    orders = (
        db.query(models.Order)
        .options(selectinload(models.Order.Items))
        .filter(models.Order.UserID == current_user.UserID)
        .order_by(models.Order.OrderID.desc())
        .all()
    )

    return orders


@router.get(
    "/{order_id}/history",
    response_model=list[schemas.OrderStatusHistoryResponse]
)
def get_order_history(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    order = db.query(models.Order).filter(
        models.Order.OrderID == order_id,
        models.Order.UserID == current_user.UserID
    ).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    history = (
        db.query(models.OrderStatusHistory)
        .filter(models.OrderStatusHistory.OrderID == order_id)
        .order_by(
            models.OrderStatusHistory.ChangedAt.asc(),
            models.OrderStatusHistory.HistoryID.asc()
        )
        .all()
    )

    return history


@router.get(
    "/{order_id}",
    response_model=schemas.OrderResponse
)
def get_order_details(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    order = (
        db.query(models.Order)
        .options(selectinload(models.Order.Items))
        .filter(
            models.Order.OrderID == order_id,
            models.Order.UserID == current_user.UserID
        )
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


@router.post(
    "/",
    response_model=schemas.OrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(
    order_data: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    try:
        # 1. Validate shipping address
        shipping_address = get_shipping_address(
            db,
            current_user.UserID,
            order_data
        )

        # 2. Validate cart and calculate total
        cart_items, total_amount = get_validated_cart(
            db,
            current_user.UserID
        )

        # 3. Create the main order
        order = create_order_record(
            db,
            current_user.UserID,
            order_data,
            shipping_address,
            total_amount
        )

        # 4. Create order items
        create_order_items(
            db,
            order.OrderID,
            cart_items
        )

        # 5. Record initial order status
        create_order_status_history(
            db,
            order.OrderID,
            current_user.UserID
        )

        # 6. Process payment
        process_payment(
            db,
            order,
            current_user.UserID
        )

        # 7. Deduct product stock
        deduct_product_stock(
            db,
            cart_items
        )

        # 8. Clear user's cart
        clear_user_cart(
            db,
            current_user.UserID
        )

        # 9. Commit all operations together
        db.commit()
        db.refresh(order)

        return order

    except HTTPException:
        db.rollback()
        raise

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while creating your order"
        )

    except Exception:
        db.rollback()
        raise
