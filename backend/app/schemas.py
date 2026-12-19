from pydantic import BaseModel, ConfigDict, Field, model_validator
from typing import Optional, Literal
from decimal import Decimal
from datetime import datetime


# =========================
# Products
# =========================

class ProductBase(BaseModel):
    CategoryID: int = Field(gt=0)
    ProductName: str = Field(min_length=1, max_length=400)
    Description: Optional[str] = None
    SKU: str = Field(min_length=1, max_length=100)
    ProductType: str = Field(max_length=60)
    Price: Decimal = Field(ge=0, max_digits=12, decimal_places=3)
    StockQuantity: int = Field(default=0, ge=0)
    ImageURL: Optional[str] = Field(default=None, max_length=1000)
    IsGiftSuitable: bool = False
    GiftDescription: Optional[str] = Field(default=None, max_length=1000)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    CategoryID: Optional[int] = Field(default=None, gt=0)
    ProductName: Optional[str] = Field(
        default=None, min_length=1, max_length=400
    )
    Description: Optional[str] = None
    SKU: Optional[str] = Field(default=None, min_length=1, max_length=100)
    ProductType: Optional[str] = Field(default=None, max_length=60)
    Price: Optional[Decimal] = Field(
        default=None, ge=0, max_digits=12, decimal_places=3
    )
    StockQuantity: Optional[int] = Field(default=None, ge=0)
    ImageURL: Optional[str] = Field(default=None, max_length=1000)
    IsGiftSuitable: Optional[bool] = None
    GiftDescription: Optional[str] = Field(default=None, max_length=1000)
    IsActive: Optional[bool] = None


class ProductResponse(ProductBase):
    ProductID: int
    IsActive: bool

    model_config = ConfigDict(from_attributes=True)


# =========================
# Categories
# =========================

class CategoryBase(BaseModel):
    CategoryName: str = Field(min_length=1, max_length=200)
    Description: Optional[str] = Field(default=None, max_length=1000)
    ImageURL: Optional[str] = Field(default=None, max_length=1000)
    ProductType: str = Field(min_length=1, max_length=60)


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    CategoryName: Optional[str] = Field(
        default=None, min_length=1, max_length=200
    )
    Description: Optional[str] = Field(default=None, max_length=1000)
    ImageURL: Optional[str] = Field(default=None, max_length=1000)
    ProductType: Optional[str] = Field(
        default=None, min_length=1, max_length=60
    )
    IsActive: Optional[bool] = None


class CategoryResponse(CategoryBase):
    CategoryID: int
    IsActive: bool

    model_config = ConfigDict(from_attributes=True)


# =========================
# Occasions
# =========================

class OccasionBase(BaseModel):
    OccasionName: str = Field(min_length=1, max_length=200)


class OccasionCreate(OccasionBase):
    pass


class OccasionUpdate(BaseModel):
    OccasionName: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200
    )
    IsActive: Optional[bool] = None


class OccasionResponse(OccasionBase):
    OccasionID: int
    IsActive: bool

    model_config = ConfigDict(from_attributes=True)


# =========================
# Age Groups
# =========================

class AgeGroupBase(BaseModel):
    AgeGroupName: str = Field(min_length=1, max_length=200)
    MinAge: Optional[int] = Field(default=None, ge=0)
    MaxAge: Optional[int] = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_age_range(self):
        if self.MaxAge is not None and self.MinAge is None:
            raise ValueError(
                "MinAge is required when MaxAge is provided"
            )

        if (
            self.MinAge is not None
            and self.MaxAge is not None
            and self.MaxAge < self.MinAge
        ):
            raise ValueError(
                "MaxAge must be greater than or equal to MinAge"
            )

        return self


class AgeGroupCreate(AgeGroupBase):
    pass


class AgeGroupUpdate(BaseModel):
    AgeGroupName: Optional[str] = Field(
        default=None, min_length=1, max_length=200
    )
    MinAge: Optional[int] = Field(default=None, ge=0)
    MaxAge: Optional[int] = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_age_range(self):
        if (
            self.MinAge is not None
            and self.MaxAge is not None
            and self.MaxAge < self.MinAge
        ):
            raise ValueError(
                "MaxAge must be greater than or equal to MinAge"
            )

        return self


class AgeGroupResponse(AgeGroupBase):
    AgeGroupID: int

    model_config = ConfigDict(from_attributes=True)


# =========================
# Product Relations
# =========================

class ProductOccasionCreate(BaseModel):
    ProductID: int = Field(gt=0)
    OccasionID: int = Field(gt=0)


class ProductAgeGroupCreate(BaseModel):
    ProductID: int = Field(gt=0)
    AgeGroupID: int = Field(gt=0)


# =========================
# Addresses
# =========================

class AddressBase(BaseModel):
    AddressLabel: Optional[str] = Field(default=None, max_length=100)
    City: str = Field(min_length=1, max_length=200)
    District: Optional[str] = Field(default=None, max_length=200)
    Street: str = Field(min_length=1, max_length=400)
    BuildingDetails: Optional[str] = Field(default=None, max_length=400)
    AdditionalNotes: Optional[str] = Field(default=None, max_length=1000)
    IsDefault: bool = False


class AddressCreate(AddressBase):
    pass


class AddressUpdate(BaseModel):
    AddressLabel: Optional[str] = Field(default=None, max_length=100)
    City: Optional[str] = Field(
        default=None, min_length=1, max_length=200
    )
    District: Optional[str] = Field(default=None, max_length=200)
    Street: Optional[str] = Field(
        default=None, min_length=1, max_length=400
    )
    BuildingDetails: Optional[str] = Field(default=None, max_length=400)
    AdditionalNotes: Optional[str] = Field(default=None, max_length=1000)
    IsDefault: Optional[bool] = None


class AddressResponse(AddressBase):
    AddressID: int
    UserID: int
    CreatedAt: datetime

    model_config = ConfigDict(from_attributes=True)


# =========================
# Users
# =========================

class UserCreate(BaseModel):
    FullName: str = Field(min_length=1, max_length=150)
    Email: str = Field(min_length=1, max_length=254)
    Phone: Optional[str] = Field(default=None, max_length=25)
    Password: str = Field(min_length=8)


class UserUpdate(BaseModel):
    FullName: Optional[str] = Field(
        default=None, min_length=1, max_length=150
    )
    Email: Optional[str] = Field(
        default=None, min_length=1, max_length=254
    )
    Phone: Optional[str] = Field(default=None, max_length=25)
    IsActive: Optional[bool] = None


class UserResponse(BaseModel):
    UserID: int
    RoleID: int
    FullName: str
    Email: str
    Phone: Optional[str] = None
    IsActive: bool
    CreatedAt: datetime

    model_config = ConfigDict(from_attributes=True)


# =========================
# Roles
# =========================

class RoleBase(BaseModel):
    RoleName: str = Field(min_length=1, max_length=20)


class RoleCreate(RoleBase):
    pass


class RoleResponse(RoleBase):
    RoleID: int

    model_config = ConfigDict(from_attributes=True)


# =========================
# Cart
# =========================

class CartItemCreate(BaseModel):
    ProductID: int = Field(gt=0)
    Quantity: int = Field(default=1, gt=0)


class CartItemUpdate(BaseModel):
    Quantity: int = Field(gt=0)


class CartItemResponse(BaseModel):
    CartItemID: int
    UserID: int
    ProductID: int
    Quantity: int
    AddedAt: datetime

    model_config = ConfigDict(from_attributes=True)


class CartProductResponse(BaseModel):
    ProductID: int
    ProductName: str
    Price: Decimal
    StockQuantity: int
    ImageURL: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class CartItemDetailResponse(BaseModel):
    CartItemID: int
    Quantity: int
    AddedAt: datetime
    Product: CartProductResponse
    Subtotal: Decimal


class CartResponse(BaseModel):
    Items: list[CartItemDetailResponse]
    TotalItems: int
    TotalPrice: Decimal


# =========================
# Orders
# =========================

class OrderCreate(BaseModel):
    AddressID: Optional[int] = Field(default=None, gt=0)
    PaymentMethod: Literal["Wallet", "CashOnDelivery"]

    ShippingFullName: str = Field(min_length=1, max_length=300)
    ShippingPhone: str = Field(min_length=1, max_length=50)

    ShippingCity: Optional[str] = Field(
        default=None, min_length=1, max_length=200
    )
    ShippingDistrict: Optional[str] = Field(default=None, max_length=200)
    ShippingStreet: Optional[str] = Field(
        default=None, min_length=1, max_length=400
    )
    ShippingDetails: Optional[str] = Field(default=None, max_length=400)

    CustomerNotes: Optional[str] = Field(default=None, max_length=1000)

    @model_validator(mode="after")
    def validate_shipping_address(self):
        if self.AddressID is None:
            if not self.ShippingCity or not self.ShippingStreet:
                raise ValueError(
                    "ShippingCity and ShippingStreet are required "
                    "when no saved address is selected"
                )

        else:
            if any([
                self.ShippingCity,
                self.ShippingDistrict,
                self.ShippingStreet,
                self.ShippingDetails
            ]):
                raise ValueError(
                    "Shipping address details must not be provided "
                    "when selecting a saved address"
                )

        return self


class OrderItemResponse(BaseModel):
    OrderItemID: int
    OrderID: int
    ProductID: Optional[int] = None
    ProductName: str
    SKU: Optional[str] = None
    Quantity: int
    UnitPrice: Decimal
    LineTotal: Optional[Decimal] = None

    model_config = ConfigDict(from_attributes=True)


class OrderResponse(BaseModel):
    OrderID: int
    UserID: int
    AddressID: Optional[int] = None
    OrderNumber: str
    OrderStatus: str
    PaymentMethod: str
    TotalAmount: Decimal

    ShippingFullName: str
    ShippingPhone: str
    ShippingCity: str
    ShippingDistrict: Optional[str] = None
    ShippingStreet: str
    ShippingDetails: Optional[str] = None
    CustomerNotes: Optional[str] = None

    CreatedAt: datetime
    UpdatedAt: Optional[datetime] = None

    Items: list[OrderItemResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class OrderStatusHistoryResponse(BaseModel):
    HistoryID: int
    OrderID: int
    OldStatus: Optional[str] = None
    NewStatus: str
    ChangedByUserID: Optional[int] = None
    ChangeNote: Optional[str] = None
    ChangedAt: datetime

    model_config = ConfigDict(from_attributes=True)


# =========================
# Payments
# =========================

class PaymentResponse(BaseModel):
    PaymentID: int
    OrderID: int
    PaymentMethod: str
    PaymentStatus: str
    Amount: Decimal
    TransactionReference: Optional[str] = None
    CreatedAt: datetime
    PaidAt: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# =========================
# Wallet
# =========================

class WalletResponse(BaseModel):
    WalletID: int
    UserID: int
    Balance: Decimal
    IsActive: bool
    CreatedAt: datetime
    UpdatedAt: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class WalletTransactionResponse(BaseModel):
    TransactionID: int
    WalletID: int
    OrderID: Optional[int] = None
    TransactionType: str
    Amount: Decimal
    Description: Optional[str] = None
    CreatedAt: datetime

    model_config = ConfigDict(from_attributes=True)


# =========================
# Authentication
# =========================

class UserLogin(BaseModel):
    Email: str = Field(min_length=1, max_length=254)
    Password: str = Field(min_length=1)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
