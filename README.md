# MIN WARAQ | Ù…Ù† ÙˆØ±Ù‚

**An Arabic-First Literary E-Commerce Web Application**

MIN WARAQ is an academic e-commerce web application developed as a university project at the University of Gharyan. It focuses on books, reading accessories, gift boxes, and products related to reading.

The project combines an Arabic-first, right-to-left user interface with a Python-based REST API and a Microsoft SQL Server database.

## Project Overview

MIN WARAQ aims to provide a simple and organized online shopping experience for readers and people interested in books and reading-related products.

The application includes a frontend built with HTML, Tailwind CSS, and JavaScript, alongside a backend developed using FastAPI and SQLAlchemy.

The project is currently maintained as an academic demonstration and development project. Some commerce operations still rely on local demo data rather than complete backend integration.

## Main Features

- Arabic-first interface with RTL layout.
- Homepage presenting the store and its products.
- Product browsing and product details.
- Product categories and related classifications.
- Shopping cart interface.
- Checkout interface with a local demo-order flow.
- User registration and login.
- JWT-based authentication in the backend.
- About, contact, privacy policy, and terms pages.
- Shared navigation bar and footer components.
- REST API endpoints for products, users, cart, addresses, orders, and wallets.

## Technology Stack

### Frontend
- HTML5
- Tailwind CSS
- JavaScript
- Fetch API
- LocalStorage

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- PyJWT
- pwdlib

### Database
- Microsoft SQL Server
- SQL Server ODBC Driver
- SQLAlchemy ORM

## Project Structure

```text
MinWaraq-Integration/
â”‚
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app/
â”‚   â”‚   â”œâ”€â”€ routers/
â”‚   â”‚   â”œâ”€â”€ static/
â”‚   â”‚   â”œâ”€â”€ database.py
â”‚   â”‚   â”œâ”€â”€ db_utils.py
â”‚   â”‚   â”œâ”€â”€ dependencies.py
â”‚   â”‚   â”œâ”€â”€ main.py
â”‚   â”‚   â”œâ”€â”€ models.py
â”‚   â”‚   â”œâ”€â”€ schemas.py
â”‚   â”‚   â””â”€â”€ security.py
â”‚   â”œâ”€â”€ .env.example
â”‚   â”œâ”€â”€ requirements.txt
â”‚   â””â”€â”€ README.md
â”‚
â”œâ”€â”€ database/
â”‚   â”œâ”€â”€ diagrams/
â”‚   â”‚   â””â”€â”€ MinWaraq-ERD.png
â”‚   â””â”€â”€ scripts/
â”‚       â””â”€â”€ MinWaraqDB_Schema.sql
â”‚
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ assets/
â”‚   â”œâ”€â”€ components/
â”‚   â”œâ”€â”€ css/
â”‚   â”œâ”€â”€ js/
â”‚   â”œâ”€â”€ pages/
â”‚   â”œâ”€â”€ index.html
â”‚   â””â”€â”€ README.md
â”‚
â””â”€â”€ README.md
```

## Database Overview

The project uses Microsoft SQL Server with a database named:

`MinWaraqDB_v2`

The database schema contains 16 tables:

1. Roles
2. Users
3. Categories
4. Occasions
5. AgeGroups
6. Products
7. Addresses
8. CartItems
9. Orders
10. OrderItems
11. OrderStatusHistory
12. Payments
13. ProductAgeGroups
14. ProductOccasions
15. Wallets
16. WalletTransactions

The Entity Relationship Diagram (ERD) is available at:

`database/diagrams/MinWaraq-ERD.png`

The SQL schema script is available at:

`database/scripts/MinWaraqDB_Schema.sql`

**Note:** The SQL script defines the database structure. It does not automatically populate the database with the complete product dataset.

## Getting Started

### Prerequisites

Before running the project, make sure the following are available:

- Python
- Microsoft SQL Server
- SQL Server ODBC Driver
- A modern web browser

### 1. Clone the Repository

```bash
git clone https://github.com/hiba6625shabaani-tech/min-waraq-ecommerce.git
cd min-waraq-ecommerce
```

### 2. Set Up the Backend

Open a terminal in the project directory and run:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend` directory.

Use `.env.example` as a reference and configure the database connection values:

```env
DB_SERVER=YOUR_SERVER_NAME
DB_NAME=MinWaraqDB_v2
DB_DRIVER=ODBC Driver 17 for SQL Server
```

The backend also requires a `SECRET_KEY` environment variable for JWT operations.

Do not commit your actual `.env` file or expose secret values.

### 4. Run the Backend

From the `backend` directory, run:

```powershell
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### 5. Run the Frontend

Open another terminal and navigate to the `frontend` directory:

```powershell
cd frontend
python -m http.server 5501
```

Then open the application in your browser:

`http://127.0.0.1:5501`

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Once the backend is running, visit:

`http://127.0.0.1:8000/docs`

The API includes endpoints for:

- Products
- Categories
- Occasions
- Age groups
- Product relationships
- User registration and authentication
- Shopping cart
- Addresses
- Orders
- Wallets

## Project Status

MIN WARAQ is an academic project developed to demonstrate the design and implementation of an e-commerce web application.

The frontend and backend include multiple implemented features. However, not all frontend commerce operations are fully integrated with the backend.

In particular:

- User authentication is connected to the backend API.
- The shopping cart currently uses local demo storage.
- Checkout can create a local demo order without submitting it to the backend.
- The presence of wallet and payment-related interfaces and database tables does not mean that a live payment gateway is integrated.

The project should therefore be considered an academic demonstration rather than a fully deployed commercial e-commerce platform.

## Academic Context

**Project:** MIN WARAQ | Ù…Ù† ÙˆØ±Ù‚
**Institution:** University of Gharyan
**Faculty:** Faculty of Information Technology
**Department:** Software Engineering

The project was developed as part of the academic coursework requirements, combining frontend development, backend API development, database design, and user interface design.
