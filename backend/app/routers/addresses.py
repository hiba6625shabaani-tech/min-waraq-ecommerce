from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Address, User
from app import schemas
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)


@router.get("/", response_model=list[schemas.AddressResponse])
def get_addresses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(Address)
        .filter(Address.UserID == current_user.UserID)
        .order_by(Address.IsDefault.desc(), Address.CreatedAt.desc())
        .all()
    )


@router.get("/{address_id}", response_model=schemas.AddressResponse)
def get_address(
    address_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    address = db.query(Address).filter(
        Address.AddressID == address_id,
        Address.UserID == current_user.UserID
    ).first()

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    return address


@router.post(
    "/",
    response_model=schemas.AddressResponse,
    status_code=status.HTTP_201_CREATED
)
def create_address(
    address_data: schemas.AddressCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if address_data.IsDefault:
        db.query(Address).filter(
            Address.UserID == current_user.UserID,
            Address.IsDefault == True
        ).update(
            {"IsDefault": False},
            synchronize_session=False
        )

    new_address = Address(
        **address_data.model_dump(),
        UserID=current_user.UserID
    )

    db.add(new_address)

    try:
        db.commit()
        db.refresh(new_address)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Could not create address"
        )

    return new_address


@router.patch("/{address_id}", response_model=schemas.AddressResponse)
def update_address(
    address_id: int,
    address_data: schemas.AddressUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    address = db.query(Address).filter(
        Address.AddressID == address_id,
        Address.UserID == current_user.UserID
    ).first()

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    update_data = address_data.model_dump(exclude_unset=True)

    if update_data.get("IsDefault") is True:
        db.query(Address).filter(
            Address.UserID == current_user.UserID,
            Address.AddressID != address_id,
            Address.IsDefault == True
        ).update(
            {"IsDefault": False},
            synchronize_session=False
        )

    for field, value in update_data.items():
        setattr(address, field, value)

    try:
        db.commit()
        db.refresh(address)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Could not update address"
        )

    return address


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(
    address_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    address = db.query(Address).filter(
        Address.AddressID == address_id,
        Address.UserID == current_user.UserID
    ).first()

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    db.delete(address)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Address cannot be deleted because it is linked to an order"
        )
