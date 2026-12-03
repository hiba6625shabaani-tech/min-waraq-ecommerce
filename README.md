# MIN WARAQ | من ورق

**A Literary E-Commerce Web App**

MIN WARAQ is an e-commerce web application designed for selling books, novels, and reading accessories. It focuses on creating a simple and pleasant shopping experience while making literary gifts easier to discover and purchase.

## Features

- User registration and authentication.
- Product and category browsing.
- Shopping cart management.
- Order creation and tracking.
- Address management.
- Digital wallet and payment support.
- Gift recommendations based on age groups and occasions.
- Admin-protected management operations.

## Technology Stack

### Frontend

- HTML
- Tailwind CSS
- JavaScript

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication

### Database

- Microsoft SQL Server

## Project Structure

```text
MinWaraq/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── database.py
│   │   ├── db_utils.py
│   │   ├── dependencies.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── security.py
│   └── requirements.txt
│
├── database/
│   ├── diagrams/
│   │   └── MinWaraq-ERD.png
│   └── scripts/
│       └── MinWaraqDB_Schema.sql
│
├── frontend/
│   ├── index.html
│   ├── README.md
│   ├── pages/
│   │   ├── shop.html
│   │   ├── product-details.html
│   │   ├── cart.html
│   │   └── checkout.html
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── main.js
│   │   ├── shop.js
│   │   ├── product-details.js
│   │   └── cart.js
│   ├── components/
│   │   ├── navbar.html
│   │   └── footer.html
│   └── assets/
│       ├── images/
│       └── icons/
│
├── .gitignore
└── README.md
```

## Backend Setup

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the backend directory:

```bash
cd MinWaraq/backend
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

5. Configure the database connection using environment variables in a `.env` file.

6. Start the development server:

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the backend server is running, interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Project Status

The backend development is substantially complete. Frontend implementation and comprehensive integration testing are the remaining development stages.

## Note

This project was developed as part of an academic e-commerce application project.
