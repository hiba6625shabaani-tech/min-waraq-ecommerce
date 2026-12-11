/*
  Min Waraq | Database schema
  Target: Microsoft SQL Server
  Database: MinWaraqDB_v2

  This script recreates the database STRUCTURE (tables, keys, constraints,
  computed column, and indexes). It does not insert the existing 54 seed rows.
  Run in SQL Server Management Studio (SSMS) with permission to create databases.
*/

USE master;
GO
IF DB_ID(N'MinWaraqDB_v2') IS NULL
    CREATE DATABASE MinWaraqDB_v2;
GO
USE MinWaraqDB_v2;
GO

/* Tables */
CREATE TABLE dbo.Roles (
    RoleID int IDENTITY(1,1) NOT NULL,
    RoleName nvarchar(20) NOT NULL,
    CONSTRAINT PK_Roles PRIMARY KEY CLUSTERED (RoleID),
    CONSTRAINT UQ_Roles_RoleName UNIQUE NONCLUSTERED (RoleName),
    CONSTRAINT CK_Roles_RoleName CHECK (RoleName IN (N'Customer', N'Admin'))
);
GO

CREATE TABLE dbo.Users (
    UserID int IDENTITY(1,1) NOT NULL,
    RoleID int NOT NULL,
    FullName nvarchar(150) NOT NULL,
    Email nvarchar(254) NOT NULL,
    Phone nvarchar(25) NULL,
    PasswordHash nvarchar(255) NOT NULL,
    IsActive bit NOT NULL CONSTRAINT DF_Users_IsActive DEFAULT ((1)),
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Users_CreatedAt DEFAULT (sysutcdatetime()),
    UpdatedAt datetime2 NULL,
    CONSTRAINT PK_Users PRIMARY KEY CLUSTERED (UserID),
    CONSTRAINT UQ_Users_Email UNIQUE NONCLUSTERED (Email),
    CONSTRAINT FK_Users_Roles FOREIGN KEY (RoleID) REFERENCES dbo.Roles(RoleID),
    CONSTRAINT CK_Users_Email_NotEmpty CHECK (LEN(LTRIM(RTRIM(Email))) > 0),
    CONSTRAINT CK_Users_PasswordHash_NotEmpty CHECK (LEN(LTRIM(RTRIM(PasswordHash))) > 0)
);
GO

CREATE TABLE dbo.Categories (
    CategoryID int IDENTITY(1,1) NOT NULL,
    CategoryName nvarchar(100) NOT NULL,
    Description nvarchar(500) NULL,
    ImageURL nvarchar(500) NULL,
    IsActive bit NOT NULL CONSTRAINT DF_Categories_IsActive DEFAULT ((1)),
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Categories_CreatedAt DEFAULT (sysutcdatetime()),
    ProductType nvarchar(30) NOT NULL,
    CONSTRAINT PK_Categories PRIMARY KEY CLUSTERED (CategoryID),
    CONSTRAINT UQ_Categories_CategoryName UNIQUE NONCLUSTERED (CategoryName),
    CONSTRAINT UQ_Categories_CategoryID_ProductType UNIQUE NONCLUSTERED (CategoryID, ProductType)
);
GO

CREATE TABLE dbo.Occasions (
    OccasionID int IDENTITY(1,1) NOT NULL,
    OccasionName nvarchar(100) NOT NULL,
    IsActive bit NOT NULL CONSTRAINT DF_Occasions_IsActive DEFAULT ((1)),
    CONSTRAINT PK_Occasions PRIMARY KEY CLUSTERED (OccasionID),
    CONSTRAINT UQ_Occasions_OccasionName UNIQUE NONCLUSTERED (OccasionName)
);
GO

CREATE TABLE dbo.AgeGroups (
    AgeGroupID int IDENTITY(1,1) NOT NULL,
    AgeGroupName nvarchar(100) NOT NULL,
    MinAge int NULL,
    MaxAge int NULL,
    CONSTRAINT PK_AgeGroups PRIMARY KEY CLUSTERED (AgeGroupID),
    CONSTRAINT UQ_AgeGroups_AgeGroupName UNIQUE NONCLUSTERED (AgeGroupName),
    CONSTRAINT CK_AgeGroups_AgeRange CHECK (
        (MinAge IS NULL AND MaxAge IS NULL)
        OR (MinAge IS NOT NULL AND MinAge >= 0 AND (MaxAge IS NULL OR MaxAge >= MinAge))
    )
);
GO

CREATE TABLE dbo.Products (
    ProductID int IDENTITY(1,1) NOT NULL,
    CategoryID int NOT NULL,
    ProductName nvarchar(200) NOT NULL,
    Description nvarchar(max) NULL,
    SKU nvarchar(50) NOT NULL,
    ProductType nvarchar(30) NOT NULL,
    Price decimal(12,3) NOT NULL,
    StockQuantity int NOT NULL CONSTRAINT DF_Products_StockQuantity DEFAULT ((0)),
    ImageURL nvarchar(500) NULL,
    IsGiftSuitable bit NOT NULL CONSTRAINT DF_Products_IsGiftSuitable DEFAULT ((0)),
    GiftDescription nvarchar(500) NULL,
    IsActive bit NOT NULL CONSTRAINT DF_Products_IsActive DEFAULT ((1)),
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Products_CreatedAt DEFAULT (sysutcdatetime()),
    UpdatedAt datetime2 NULL,
    CONSTRAINT PK_Products PRIMARY KEY CLUSTERED (ProductID),
    CONSTRAINT UQ_Products_SKU UNIQUE NONCLUSTERED (SKU),
    CONSTRAINT FK_Products_Categories_ProductType FOREIGN KEY (CategoryID, ProductType)
        REFERENCES dbo.Categories(CategoryID, ProductType),
    CONSTRAINT CK_Products_Price CHECK (Price >= 0),
    CONSTRAINT CK_Products_ProductType CHECK (ProductType IN (N'Book', N'Novel', N'Bookmark', N'Notebook', N'GiftCard', N'GiftBox')),
    CONSTRAINT CK_Products_StockQuantity CHECK (StockQuantity >= 0)
);
GO

CREATE TABLE dbo.Addresses (
    AddressID int IDENTITY(1,1) NOT NULL,
    UserID int NOT NULL,
    AddressLabel nvarchar(50) NULL,
    City nvarchar(100) NOT NULL,
    District nvarchar(100) NULL,
    Street nvarchar(200) NOT NULL,
    BuildingDetails nvarchar(200) NULL,
    AdditionalNotes nvarchar(500) NULL,
    IsDefault bit NOT NULL CONSTRAINT DF_Addresses_IsDefault DEFAULT ((0)),
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Addresses_CreatedAt DEFAULT (sysutcdatetime()),
    CONSTRAINT PK_Addresses PRIMARY KEY CLUSTERED (AddressID),
    CONSTRAINT FK_Addresses_Users FOREIGN KEY (UserID) REFERENCES dbo.Users(UserID)
);
GO

CREATE TABLE dbo.CartItems (
    CartItemID int IDENTITY(1,1) NOT NULL,
    UserID int NOT NULL,
    ProductID int NOT NULL,
    Quantity int NOT NULL CONSTRAINT DF_CartItems_Quantity DEFAULT ((1)),
    AddedAt datetime2 NOT NULL CONSTRAINT DF_CartItems_AddedAt DEFAULT (sysutcdatetime()),
    CONSTRAINT PK_CartItems PRIMARY KEY CLUSTERED (CartItemID),
    CONSTRAINT UQ_CartItems_UserID_ProductID UNIQUE NONCLUSTERED (UserID, ProductID),
    CONSTRAINT FK_CartItems_Users FOREIGN KEY (UserID) REFERENCES dbo.Users(UserID),
    CONSTRAINT FK_CartItems_Products FOREIGN KEY (ProductID) REFERENCES dbo.Products(ProductID),
    CONSTRAINT CK_CartItems_Quantity CHECK (Quantity > 0)
);
GO

CREATE TABLE dbo.Orders (
    OrderID int IDENTITY(1,1) NOT NULL,
    UserID int NOT NULL,
    AddressID int NULL,
    OrderNumber nvarchar(30) NOT NULL,
    OrderStatus nvarchar(30) NOT NULL CONSTRAINT DF_Orders_OrderStatus DEFAULT (N'Pending'),
    PaymentMethod nvarchar(30) NOT NULL,
    TotalAmount decimal(12,3) NOT NULL,
    ShippingFullName nvarchar(150) NOT NULL,
    ShippingPhone nvarchar(25) NOT NULL,
    ShippingCity nvarchar(100) NOT NULL,
    ShippingDistrict nvarchar(100) NULL,
    ShippingStreet nvarchar(200) NOT NULL,
    ShippingDetails nvarchar(200) NULL,
    CustomerNotes nvarchar(500) NULL,
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Orders_CreatedAt DEFAULT (sysutcdatetime()),
    UpdatedAt datetime2 NULL,
    CONSTRAINT PK_Orders PRIMARY KEY CLUSTERED (OrderID),
    CONSTRAINT UQ_Orders_OrderNumber UNIQUE NONCLUSTERED (OrderNumber),
    CONSTRAINT FK_Orders_Users FOREIGN KEY (UserID) REFERENCES dbo.Users(UserID),
    CONSTRAINT FK_Orders_Addresses FOREIGN KEY (AddressID) REFERENCES dbo.Addresses(AddressID),
    CONSTRAINT CK_Orders_OrderStatus CHECK (OrderStatus IN (N'Pending', N'Confirmed', N'Processing', N'Shipped', N'Delivered', N'Cancelled')),
    CONSTRAINT CK_Orders_PaymentMethod CHECK (PaymentMethod IN (N'Wallet', N'CashOnDelivery')),
    CONSTRAINT CK_Orders_TotalAmount CHECK (TotalAmount >= 0)
);
GO

CREATE TABLE dbo.OrderItems (
    OrderItemID int IDENTITY(1,1) NOT NULL,
    OrderID int NOT NULL,
    ProductID int NULL,
    ProductName nvarchar(200) NOT NULL,
    SKU nvarchar(50) NULL,
    Quantity int NOT NULL,
    UnitPrice decimal(12,3) NOT NULL,
    LineTotal AS (CONVERT(decimal(12,3), Quantity * UnitPrice)) PERSISTED,
    CONSTRAINT PK_OrderItems PRIMARY KEY CLUSTERED (OrderItemID),
    CONSTRAINT FK_OrderItems_Orders FOREIGN KEY (OrderID) REFERENCES dbo.Orders(OrderID),
    CONSTRAINT FK_OrderItems_Products FOREIGN KEY (ProductID) REFERENCES dbo.Products(ProductID),
    CONSTRAINT CK_OrderItems_Quantity CHECK (Quantity > 0),
    CONSTRAINT CK_OrderItems_UnitPrice CHECK (UnitPrice >= 0)
);
GO

CREATE TABLE dbo.OrderStatusHistory (
    HistoryID int IDENTITY(1,1) NOT NULL,
    OrderID int NOT NULL,
    OldStatus nvarchar(30) NULL,
    NewStatus nvarchar(30) NOT NULL,
    ChangedByUserID int NULL,
    ChangeNote nvarchar(500) NULL,
    ChangedAt datetime2 NOT NULL CONSTRAINT DF_OrderStatusHistory_ChangedAt DEFAULT (sysutcdatetime()),
    CONSTRAINT PK_OrderStatusHistory PRIMARY KEY CLUSTERED (HistoryID),
    CONSTRAINT FK_OrderStatusHistory_Orders FOREIGN KEY (OrderID) REFERENCES dbo.Orders(OrderID),
    CONSTRAINT FK_OrderStatusHistory_Users FOREIGN KEY (ChangedByUserID) REFERENCES dbo.Users(UserID)
);
GO

CREATE TABLE dbo.Payments (
    PaymentID int IDENTITY(1,1) NOT NULL,
    OrderID int NOT NULL,
    PaymentMethod nvarchar(30) NOT NULL,
    PaymentStatus nvarchar(30) NOT NULL CONSTRAINT DF_Payments_PaymentStatus DEFAULT (N'Pending'),
    Amount decimal(12,3) NOT NULL,
    TransactionReference nvarchar(100) NULL,
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Payments_CreatedAt DEFAULT (sysutcdatetime()),
    PaidAt datetime2 NULL,
    CONSTRAINT PK_Payments PRIMARY KEY CLUSTERED (PaymentID),
    CONSTRAINT FK_Payments_Orders FOREIGN KEY (OrderID) REFERENCES dbo.Orders(OrderID),
    CONSTRAINT CK_Payments_Amount CHECK (Amount >= 0),
    CONSTRAINT CK_Payments_Method CHECK (PaymentMethod IN (N'Wallet', N'CashOnDelivery')),
    CONSTRAINT CK_Payments_Status CHECK (PaymentStatus IN (N'Pending', N'Paid', N'Failed', N'Refunded'))
);
GO

CREATE TABLE dbo.ProductAgeGroups (
    ProductID int NOT NULL,
    AgeGroupID int NOT NULL,
    CONSTRAINT PK_ProductAgeGroups PRIMARY KEY CLUSTERED (ProductID, AgeGroupID),
    CONSTRAINT FK_ProductAgeGroups_Products FOREIGN KEY (ProductID) REFERENCES dbo.Products(ProductID),
    CONSTRAINT FK_ProductAgeGroups_AgeGroups FOREIGN KEY (AgeGroupID) REFERENCES dbo.AgeGroups(AgeGroupID)
);
GO

CREATE TABLE dbo.ProductOccasions (
    ProductID int NOT NULL,
    OccasionID int NOT NULL,
    CONSTRAINT PK_ProductOccasions PRIMARY KEY CLUSTERED (ProductID, OccasionID),
    CONSTRAINT FK_ProductOccasions_Products FOREIGN KEY (ProductID) REFERENCES dbo.Products(ProductID),
    CONSTRAINT FK_ProductOccasions_Occasions FOREIGN KEY (OccasionID) REFERENCES dbo.Occasions(OccasionID)
);
GO

CREATE TABLE dbo.Wallets (
    WalletID int IDENTITY(1,1) NOT NULL,
    UserID int NOT NULL,
    Balance decimal(12,3) NOT NULL CONSTRAINT DF_Wallets_Balance DEFAULT ((0)),
    IsActive bit NOT NULL CONSTRAINT DF_Wallets_IsActive DEFAULT ((1)),
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_Wallets_CreatedAt DEFAULT (sysutcdatetime()),
    UpdatedAt datetime2 NULL,
    CONSTRAINT PK_Wallets PRIMARY KEY CLUSTERED (WalletID),
    CONSTRAINT UQ_Wallets_UserID UNIQUE NONCLUSTERED (UserID),
    CONSTRAINT FK_Wallets_Users FOREIGN KEY (UserID) REFERENCES dbo.Users(UserID),
    CONSTRAINT CK_Wallets_Balance CHECK (Balance >= 0)
);
GO

CREATE TABLE dbo.WalletTransactions (
    TransactionID int IDENTITY(1,1) NOT NULL,
    WalletID int NOT NULL,
    OrderID int NULL,
    TransactionType nvarchar(20) NOT NULL,
    Amount decimal(12,3) NOT NULL,
    Description nvarchar(300) NULL,
    CreatedAt datetime2 NOT NULL CONSTRAINT DF_WalletTransactions_CreatedAt DEFAULT (sysutcdatetime()),
    CONSTRAINT PK_WalletTransactions PRIMARY KEY CLUSTERED (TransactionID),
    CONSTRAINT FK_WalletTransactions_Wallets FOREIGN KEY (WalletID) REFERENCES dbo.Wallets(WalletID),
    CONSTRAINT FK_WalletTransactions_Orders FOREIGN KEY (OrderID) REFERENCES dbo.Orders(OrderID),
    CONSTRAINT CK_WalletTransactions_Amount CHECK (Amount > 0),
    CONSTRAINT CK_WalletTransactions_Type CHECK (TransactionType IN (N'Credit', N'Debit', N'Refund'))
);
GO

/* Additional indexes */
CREATE UNIQUE NONCLUSTERED INDEX UX_Addresses_UserID_Default
    ON dbo.Addresses(UserID) WHERE IsDefault = 1;
CREATE NONCLUSTERED INDEX IX_CartItems_UserID ON dbo.CartItems(UserID);
CREATE NONCLUSTERED INDEX IX_OrderItems_OrderID ON dbo.OrderItems(OrderID);
CREATE NONCLUSTERED INDEX IX_Orders_UserID_CreatedAt ON dbo.Orders(UserID, CreatedAt);
CREATE NONCLUSTERED INDEX IX_OrderStatusHistory_OrderID_ChangedAt ON dbo.OrderStatusHistory(OrderID, ChangedAt);
CREATE NONCLUSTERED INDEX IX_Payments_OrderID_CreatedAt ON dbo.Payments(OrderID, CreatedAt);
CREATE NONCLUSTERED INDEX IX_ProductAgeGroups_AgeGroupID ON dbo.ProductAgeGroups(AgeGroupID, ProductID);
CREATE NONCLUSTERED INDEX IX_ProductOccasions_OccasionID ON dbo.ProductOccasions(OccasionID, ProductID);
CREATE NONCLUSTERED INDEX IX_Products_Active_Category ON dbo.Products(IsActive, CategoryID);
CREATE NONCLUSTERED INDEX IX_Products_CategoryID ON dbo.Products(CategoryID);
CREATE NONCLUSTERED INDEX IX_WalletTransactions_WalletID_CreatedAt ON dbo.WalletTransactions(WalletID, CreatedAt);
GO

PRINT N'MinWaraqDB_v2 schema creation completed.';
PRINT N'Note: seed/reference rows are not included in this schema script.';
GO
