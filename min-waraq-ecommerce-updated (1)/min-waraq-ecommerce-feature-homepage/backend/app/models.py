from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Numeric,
    Boolean,
    DateTime,
    Unicode,
    ForeignKey,
    ForeignKeyConstraint,
    UniqueConstraint,
    CheckConstraint,
    Index,
    Computed,
    text
)

from sqlalchemy.orm import relationship

from app.database import Base


class Product(Base):
    __tablename__ = "Products"
    __table_args__ = (
        ForeignKeyConstraint(
            ["CategoryID", "ProductType"],
            ["dbo.Categories.CategoryID", "dbo.Categories.ProductType"],
            name="FK_Products_Categories_ProductType"
        ),
        CheckConstraint(
            "Price >= 0",
            name="CK_Products_Price"
        ),
        CheckConstraint(
            "StockQuantity >= 0",
            name="CK_Products_StockQuantity"
        ),
        CheckConstraint(
            "ProductType IN (N'GiftBox', N'GiftCard', N'Notebook', "
            "N'Bookmark', N'Novel', N'Book')",
            name="CK_Products_ProductType"
        ),

        Index(
            "IX_Products_Active_Category",
            "IsActive",
            "CategoryID"
        ),
        Index(
            "IX_Products_CategoryID",
            "CategoryID"
        ),
        {"schema": "dbo"}
    )

    ProductID = Column(Integer, primary_key=True, autoincrement=True)
    CategoryID = Column(Integer, nullable=False)
    ProductName = Column(Unicode(400), nullable=False)
    Description = Column(Unicode, nullable=True)
    SKU = Column(Unicode(100), nullable=False, unique=True)
    ProductType = Column(Unicode(60), nullable=False)
    Price = Column(Numeric(12, 3), nullable=False)
    StockQuantity = Column(Integer, nullable=False, server_default=text("0"))
    ImageURL = Column(Unicode(1000), nullable=True)
    IsGiftSuitable = Column(Boolean, nullable=False, server_default=text("0"))
    GiftDescription = Column(Unicode(1000), nullable=True)
    IsActive = Column(Boolean, nullable=False, server_default=text("1"))
    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )
    UpdatedAt = Column(DateTime, nullable=True)

    OccasionLinks = relationship(
        "ProductOccasion",
        back_populates="Product"
    )

    AgeGroupLinks = relationship(
        "ProductAgeGroup",
        back_populates="Product"
    )


class Category(Base):
    __tablename__ = "Categories"
    __table_args__ = (
        UniqueConstraint(
            "CategoryID",
            "ProductType",
            name="UQ_Categories_CategoryID_ProductType"
        ),
        {"schema": "dbo"}
    )

    CategoryID = Column(Integer, primary_key=True, autoincrement=True)
    CategoryName = Column(Unicode(200), nullable=False, unique=True)
    Description = Column(Unicode(1000), nullable=True)
    ImageURL = Column(Unicode(1000), nullable=True)
    IsActive = Column(Boolean, nullable=False, server_default=text("1"))
    CreatedAt = Column(DateTime, nullable=False,
                       server_default=text("sysutcdatetime()"))
    ProductType = Column(Unicode(60), nullable=False)


class Occasion(Base):
    __tablename__ = "Occasions"
    __table_args__ = {"schema": "dbo"}

    OccasionID = Column(Integer, primary_key=True, autoincrement=True)
    OccasionName = Column(Unicode(200), nullable=False, unique=True)
    IsActive = Column(Boolean, nullable=False, server_default=text("1"))
    ProductLinks = relationship(
        "ProductOccasion",
        back_populates="Occasion"
    )


class AgeGroup(Base):
    __tablename__ = "AgeGroups"
    __table_args__ = (
        CheckConstraint(
            "(MinAge IS NULL AND MaxAge IS NULL) OR "
            "(MinAge IS NOT NULL AND MinAge >= 0 AND "
            "(MaxAge IS NULL OR MaxAge >= MinAge))",
            name="CK_AgeGroups_AgeRange"
        ),
        {"schema": "dbo"}
    )

    AgeGroupID = Column(Integer, primary_key=True, autoincrement=True)
    AgeGroupName = Column(Unicode(200), nullable=False, unique=True)
    MinAge = Column(Integer, nullable=True)
    MaxAge = Column(Integer, nullable=True)
    ProductLinks = relationship(
        "ProductAgeGroup",
        back_populates="AgeGroup"
    )


class ProductOccasion(Base):
    __tablename__ = "ProductOccasions"
    __table_args__ = {"schema": "dbo"}

    ProductID = Column(
        Integer,
        ForeignKey("dbo.Products.ProductID"),
        primary_key=True
    )

    OccasionID = Column(
        Integer,
        ForeignKey("dbo.Occasions.OccasionID"),
        primary_key=True
    )

    Product = relationship(
        "Product",
        back_populates="OccasionLinks"
    )

    Occasion = relationship(
        "Occasion",
        back_populates="ProductLinks"
    )


class ProductAgeGroup(Base):
    __tablename__ = "ProductAgeGroups"
    __table_args__ = {"schema": "dbo"}

    ProductID = Column(
        Integer,
        ForeignKey("dbo.Products.ProductID"),
        primary_key=True
    )

    AgeGroupID = Column(
        Integer,
        ForeignKey("dbo.AgeGroups.AgeGroupID"),
        primary_key=True
    )

    Product = relationship(
        "Product",
        back_populates="AgeGroupLinks"
    )

    AgeGroup = relationship(
        "AgeGroup",
        back_populates="ProductLinks"
    )


class Address(Base):
    __tablename__ = "Addresses"
    __table_args__ = (
        Index(
            "UX_Addresses_UserID_Default",
            "UserID",
            unique=True,
            mssql_where=text("IsDefault = 1")
        ),
        {"schema": "dbo"}
    )

    AddressID = Column(Integer, primary_key=True, autoincrement=True)
    UserID = Column(Integer, ForeignKey("dbo.Users.UserID"), nullable=False)

    AddressLabel = Column(Unicode(100), nullable=True)
    City = Column(Unicode(200), nullable=False)
    District = Column(Unicode(200), nullable=True)
    Street = Column(Unicode(400), nullable=False)
    BuildingDetails = Column(Unicode(400), nullable=True)
    AdditionalNotes = Column(Unicode(1000), nullable=True)

    IsDefault = Column(Boolean, nullable=False, server_default=text("0"))
    CreatedAt = Column(DateTime, nullable=False,
                       server_default=text("sysutcdatetime()"))


class User(Base):
    __tablename__ = "Users"
    __table_args__ = (
        CheckConstraint(
            "LEN(LTRIM(RTRIM(Email))) > 0",
            name="CK_Users_Email_NotEmpty"
        ),
        CheckConstraint(
            "LEN(LTRIM(RTRIM(PasswordHash))) > 0",
            name="CK_Users_PasswordHash_NotEmpty"
        ),
        {"schema": "dbo"}
    )

    UserID = Column(Integer, primary_key=True, autoincrement=True)

    RoleID = Column(
        Integer,
        ForeignKey("dbo.Roles.RoleID"),
        nullable=False
    )

    FullName = Column(Unicode(150), nullable=False)
    Email = Column(Unicode(254), nullable=False, unique=True)
    Phone = Column(Unicode(25), nullable=True)
    PasswordHash = Column(Unicode(255), nullable=False)

    IsActive = Column(Boolean, nullable=False, server_default=text("1"))

    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )

    UpdatedAt = Column(DateTime, nullable=True)


class Role(Base):
    __tablename__ = "Roles"
    __table_args__ = (
        CheckConstraint(
            "RoleName IN (N'Customer', N'Admin')",
            name="CK_Roles_RoleName"
        ),
        {"schema": "dbo"}
    )

    RoleID = Column(Integer, primary_key=True, autoincrement=True)

    RoleName = Column(
        Unicode(20),
        nullable=False,
        unique=True
    )


class CartItem(Base):
    __tablename__ = "CartItems"
    __table_args__ = (
        UniqueConstraint(
            "UserID",
            "ProductID",
            name="UQ_CartItems_User_Product"
        ),
        CheckConstraint(
            "Quantity > 0",
            name="CK_CartItems_Quantity"
        ),
        Index("IX_CartItems_UserID", "UserID"),
        {"schema": "dbo"}
    )

    CartItemID = Column(Integer, primary_key=True, autoincrement=True)

    UserID = Column(
        Integer,
        ForeignKey("dbo.Users.UserID"),
        nullable=False
    )

    ProductID = Column(
        Integer,
        ForeignKey("dbo.Products.ProductID"),
        nullable=False
    )

    Quantity = Column(
        Integer,
        nullable=False,
        server_default=text("1")
    )

    AddedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )


class Order(Base):
    __tablename__ = "Orders"
    __table_args__ = (
        CheckConstraint(
            "OrderStatus IN (N'Pending', N'Confirmed', N'Processing', "
            "N'Shipped', N'Delivered', N'Cancelled')",
            name="CK_Orders_OrderStatus"
        ),
        CheckConstraint(
            "PaymentMethod IN (N'Wallet', N'CashOnDelivery')",
            name="CK_Orders_PaymentMethod"
        ),
        CheckConstraint(
            "TotalAmount >= 0",
            name="CK_Orders_TotalAmount"
        ),
        Index(
            "IX_Orders_UserID_CreatedAt",
            "UserID",
            "CreatedAt"
        ),
        {"schema": "dbo"}
    )

    OrderID = Column(Integer, primary_key=True, autoincrement=True)

    UserID = Column(
        Integer,
        ForeignKey("dbo.Users.UserID"),
        nullable=False
    )

    AddressID = Column(
        Integer,
        ForeignKey("dbo.Addresses.AddressID"),
        nullable=True
    )

    OrderNumber = Column(Unicode(60), nullable=False, unique=True)
    OrderStatus = Column(
        Unicode(60),
        nullable=False,
        server_default=text("'Pending'")
    )
    PaymentMethod = Column(Unicode(60), nullable=False)

    TotalAmount = Column(Numeric(12, 3), nullable=False)

    ShippingFullName = Column(Unicode(300), nullable=False)
    ShippingPhone = Column(Unicode(50), nullable=False)
    ShippingCity = Column(Unicode(200), nullable=False)
    ShippingDistrict = Column(Unicode(200), nullable=True)
    ShippingStreet = Column(Unicode(400), nullable=False)
    ShippingDetails = Column(Unicode(400), nullable=True)
    CustomerNotes = Column(Unicode(1000), nullable=True)

    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )

    UpdatedAt = Column(DateTime, nullable=True)
    Items = relationship(
        "OrderItem",
        back_populates="Order"
    )


class OrderItem(Base):
    __tablename__ = "OrderItems"
    __table_args__ = (
        CheckConstraint(
            "Quantity > 0",
            name="CK_OrderItems_Quantity"
        ),
        CheckConstraint(
            "UnitPrice >= 0",
            name="CK_OrderItems_UnitPrice"
        ),
        Index("IX_OrderItems_OrderID", "OrderID"),
        {"schema": "dbo"}
    )

    OrderItemID = Column(Integer, primary_key=True, autoincrement=True)

    OrderID = Column(
        Integer,
        ForeignKey("dbo.Orders.OrderID"),
        nullable=False
    )

    ProductID = Column(
        Integer,
        ForeignKey("dbo.Products.ProductID"),
        nullable=True
    )

    ProductName = Column(Unicode(400), nullable=False)
    SKU = Column(Unicode(100), nullable=True)

    Quantity = Column(Integer, nullable=False)
    UnitPrice = Column(Numeric(12, 3), nullable=False)

    LineTotal = Column(
        Numeric(12, 3),
        Computed("[Quantity] * [UnitPrice]"),
        nullable=True
    )
    Order = relationship(
        "Order",
        back_populates="Items"
    )


class OrderStatusHistory(Base):
    __tablename__ = "OrderStatusHistory"
    __table_args__ = (
        Index(
            "IX_OrderStatusHistory_OrderID_ChangedAt",
            "OrderID",
            "ChangedAt"
        ),
        {"schema": "dbo"}
    )

    HistoryID = Column(Integer, primary_key=True, autoincrement=True)

    OrderID = Column(
        Integer,
        ForeignKey("dbo.Orders.OrderID"),
        nullable=False
    )

    OldStatus = Column(Unicode(60), nullable=True)
    NewStatus = Column(Unicode(60), nullable=False)

    ChangedByUserID = Column(
        Integer,
        ForeignKey("dbo.Users.UserID"),
        nullable=True
    )

    ChangeNote = Column(Unicode(1000), nullable=True)

    ChangedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )


class Payment(Base):
    __tablename__ = "Payments"
    __table_args__ = (
        CheckConstraint(
            "Amount >= 0",
            name="CK_Payments_Amount"
        ),
        CheckConstraint(
            "PaymentMethod IN (N'Wallet', N'CashOnDelivery')",
            name="CK_Payments_Method"
        ),
        CheckConstraint(
            "PaymentStatus IN (N'Pending', N'Paid', N'Failed', N'Refunded')",
            name="CK_Payments_Status"
        ),
        Index(
            "IX_Payments_OrderID_CreatedAt",
            "OrderID",
            "CreatedAt"
        ),
        {"schema": "dbo"}
    )

    PaymentID = Column(Integer, primary_key=True, autoincrement=True)

    OrderID = Column(
        Integer,
        ForeignKey("dbo.Orders.OrderID"),
        nullable=False
    )

    PaymentMethod = Column(Unicode(60), nullable=False)

    PaymentStatus = Column(
        Unicode(60),
        nullable=False,
        server_default=text("'Pending'")
    )

    Amount = Column(Numeric(12, 3), nullable=False)

    TransactionReference = Column(Unicode(200), nullable=True)

    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )

    PaidAt = Column(DateTime, nullable=True)


class Wallet(Base):
    __tablename__ = "Wallets"
    __table_args__ = (
        CheckConstraint(
            "Balance >= 0",
            name="CK_Wallets_Balance"
        ),
        {"schema": "dbo"}
    )

    WalletID = Column(Integer, primary_key=True, autoincrement=True)

    UserID = Column(
        Integer,
        ForeignKey("dbo.Users.UserID"),
        nullable=False,
        unique=True,
    )

    Balance = Column(
        Numeric(12, 3),
        nullable=False,
        server_default=text("0")
    )

    IsActive = Column(
        Boolean,
        nullable=False,
        server_default=text("1")
    )

    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )

    UpdatedAt = Column(DateTime, nullable=True)


class WalletTransaction(Base):
    __tablename__ = "WalletTransactions"
    __table_args__ = (
        CheckConstraint(
            "Amount > 0",
            name="CK_WalletTransactions_Amount"
        ),
        CheckConstraint(
            "TransactionType IN (N'Credit', N'Debit', N'Refund')",
            name="CK_WalletTransactions_Type"
        ),
        Index(
            "IX_WalletTransactions_WalletID_CreatedAt",
            "WalletID",
            text("CreatedAt DESC")
        ),
        {"schema": "dbo"}
    )

    TransactionID = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    WalletID = Column(
        Integer,
        ForeignKey("dbo.Wallets.WalletID"),
        nullable=False
    )

    OrderID = Column(
        Integer,
        ForeignKey("dbo.Orders.OrderID"),
        nullable=True
    )

    TransactionType = Column(
        Unicode(40),
        nullable=False
    )

    Amount = Column(
        Numeric(12, 3),
        nullable=False
    )

    Description = Column(
        Unicode(600),
        nullable=True
    )

    CreatedAt = Column(
        DateTime,
        nullable=False,
        server_default=text("sysutcdatetime()")
    )
