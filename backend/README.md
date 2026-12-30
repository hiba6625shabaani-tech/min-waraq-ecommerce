# MIN WARAQ | Backend API



**FastAPI Backend for MIN WARAQ E-Commerce Application**



## 1. Overview



The MIN WARAQ backend is a REST API developed using Python and FastAPI.



It provides server-side functionality for user authentication, product management, product classification, addresses, shopping carts, orders, and wallet-related resources.



The backend uses SQLAlchemy for database interaction and Microsoft SQL Server as its database management system.



## 2. Technology Stack



- Python

- FastAPI

- Uvicorn

- SQLAlchemy

- Pydantic

- Microsoft SQL Server

- PyODBC

- PyJWT

- pwdlib

- python-dotenv



## 3. Project Structure



```text

backend/

â”œâ”€â”€ app/

â”‚   â”œâ”€â”€ routers/

â”‚   â”‚   â”œâ”€â”€ addresses.py

â”‚   â”‚   â”œâ”€â”€ age_groups.py

â”‚   â”‚   â”œâ”€â”€ cart.py

â”‚   â”‚   â”œâ”€â”€ categories.py

â”‚   â”‚   â”œâ”€â”€ occasions.py

â”‚   â”‚   â”œâ”€â”€ orders.py

â”‚   â”‚   â”œâ”€â”€ products.py

â”‚   â”‚   â”œâ”€â”€ product_relations.py

â”‚   â”‚   â”œâ”€â”€ users.py

â”‚   â”‚   â””â”€â”€ wallets.py

â”‚   â”œâ”€â”€ static/

â”‚   â”‚   â””â”€â”€ images/

â”‚   â”‚       â””â”€â”€ products/

â”‚   â”œâ”€â”€ database.py

â”‚   â”œâ”€â”€ db_utils.py

â”‚   â”œâ”€â”€ dependencies.py

â”‚   â”œâ”€â”€ main.py

â”‚   â”œâ”€â”€ models.py

â”‚   â”œâ”€â”€ schemas.py

â”‚   â””â”€â”€ security.py

â”œâ”€â”€ .env.example

â”œâ”€â”€ requirements.txt

â””â”€â”€ README.md

```



## 4. API Architecture



The application is organized into separate routers to keep API responsibilities modular.



| Router | Responsibility |

|---|---|

| `products.py` | Product-related endpoints |

| `categories.py` | Product categories |

| `occasions.py` | Occasion classifications |

| `age_groups.py` | Age group classifications |

| `product_relations.py` | Relationships between products, occasions, and age groups |

| `users.py` | User registration, login, and account information |

| `cart.py` | Shopping cart endpoints |

| `addresses.py` | User address management |

| `orders.py` | Order-related endpoints |

| `wallets.py` | Wallet-related endpoints |



The main application file, `main.py`, configures the FastAPI application, registers routers, configures CORS, mounts static files, and defines the root endpoint.



## 5. Database Configuration



The backend connects to Microsoft SQL Server using SQLAlchemy and the PyODBC driver.



The database name used by the project is:



`MinWaraqDB_v2`



Database connection settings are loaded from environment variables using `python-dotenv`.



### Environment Variables



Create a `.env` file inside the `backend` directory.



Use `.env.example` as a reference:



```env

DB_SERVER=YOUR_SERVER_NAME

DB_NAME=MinWaraqDB_v2

DB_DRIVER=ODBC Driver 17 for SQL Server

```



The backend also requires:



- `SECRET_KEY`: Used for JWT token operations.



The application uses Windows Trusted Connection for SQL Server authentication.



Do not commit the actual `.env` file or expose secret values.



### Database Session Management



`database.py` provides:



- SQLAlchemy database engine.

- Connection configuration.

- `SessionLocal` session factory.

- Declarative model base.

- `get_db()` dependency for database session management.



Database sessions are closed after request processing.



## 6. Authentication and Security



The backend implements token-based authentication using JSON Web Tokens (JWT).



### Registration



Endpoint:



`POST /users/register`



The registration process includes:



- Checking whether the email address is already registered.

- Hashing the user's password.

- Creating a customer account.

- Creating an associated wallet with an initial balance of zero.

- Saving the records to the database.



### Login



Endpoint:



`POST /users/login`



The login process includes:



- Validating the user's email and password.

- Checking whether the account is active.

- Generating a JWT access token after successful authentication.



### Current User



Endpoint:



`GET /users/me`



This endpoint retrieves the authenticated user's account information.



### JWT Configuration



The security module uses the following configuration:



| Variable | Description |

|---|---|

| `SECRET_KEY` | Required secret used for token signing |

| `ALGORITHM` | JWT algorithm; defaults to `HS256` |

| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time; defaults to 30 minutes |



Passwords are hashed using `pwdlib` with Argon2 support.



## 7. CORS Configuration



The backend allows requests from the local frontend development origins:



- `http://localhost:5500`

- `http://127.0.0.1:5500`

- `http://localhost:5501`

- `http://127.0.0.1:5501`



The CORS configuration allows credentials, methods, and headers.



## 8. Static Files



The application mounts static resources under:



`/static`



Product images are stored in:



`app/static/images/products/`



## 9. Installation and Setup



### Prerequisites



- Python

- Microsoft SQL Server

- Microsoft ODBC Driver for SQL Server



### 1. Create a Virtual Environment



From the project root:



```powershell

cd backend

python -m venv .venv

```



### 2. Activate the Environment



```powershell

.venv\Scripts\Activate.ps1

```



### 3. Install Dependencies



```powershell

pip install -r requirements.txt

```



### 4. Configure Environment Variables



Create and configure the `.env` file as described in the Database Configuration section.



Ensure that the SQL Server database and required schema are available.



## 10. Running the API



From the `backend` directory, run:



```powershell

python -m uvicorn app.main:app --reload

```



The API runs locally at:



`http://127.0.0.1:8000`



### Root Endpoint



`GET /`



The root endpoint returns a welcome message and the API running status.



### Interactive API Documentation



FastAPI automatically provides Swagger UI at:



`http://127.0.0.1:8000/docs`



## 11. Dependencies



The project dependencies are maintained in `requirements.txt`.



Main packages include:



- `fastapi`

- `uvicorn`

- `SQLAlchemy`

- `pyodbc`

- `python-dotenv`

- `pwdlib[argon2]`

- `PyJWT`

- `python-multipart`



## 12. Integration Notes



The backend provides API resources for several commerce operations.



However, backend endpoint availability does not necessarily mean that every corresponding frontend operation is fully integrated.



In the current frontend implementation:



- User registration and login communicate with the backend.

- The shopping cart currently uses local browser storage.

- Checkout can create a local demo order without submitting it to the backend.



Wallet and payment-related backend resources should not be interpreted as evidence of a live external payment gateway integration.



## 13. Development Notes



- Keep API responsibilities organized by router.

- Use shared database dependencies for session management.

- Validate incoming and outgoing data through Pydantic schemas.

- Keep sensitive configuration in environment variables.

- Do not expose passwords, secret keys, or database credentials.

- Verify actual endpoint behavior before documenting new functionality.
