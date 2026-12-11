from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/wallet",
    tags=["Wallet"]
)


@router.get(
    "/",
    response_model=schemas.WalletResponse
)
def get_my_wallet(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    wallet = db.query(models.Wallet).filter(
        models.Wallet.UserID == current_user.UserID
    ).first()

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found"
        )

    return wallet


@router.get(
    "/transactions",
    response_model=list[schemas.WalletTransactionResponse]
)
def get_wallet_transactions(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    wallet = db.query(models.Wallet).filter(
        models.Wallet.UserID == current_user.UserID
    ).first()

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found"
        )

    transactions = db.query(
        models.WalletTransaction
    ).filter(
        models.WalletTransaction.WalletID == wallet.WalletID
    ).order_by(
        models.WalletTransaction.CreatedAt.desc(),
        models.WalletTransaction.TransactionID.desc()
    ).offset(
        (page - 1) * page_size
    ).limit(
        page_size
    ).all()

    return transactions


@router.get(
    "/transactions/{transaction_id}",
    response_model=schemas.WalletTransactionResponse
)
def get_wallet_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    wallet = db.query(models.Wallet).filter(
        models.Wallet.UserID == current_user.UserID
    ).first()

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found"
        )

    transaction = db.query(
        models.WalletTransaction
    ).filter(
        models.WalletTransaction.TransactionID == transaction_id,
        models.WalletTransaction.WalletID == wallet.WalletID
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )

    return transaction
