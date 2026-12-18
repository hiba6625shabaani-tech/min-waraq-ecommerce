from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    products,
    categories,
    occasions,
    age_groups,
    product_relations,
    users,
    cart,
    addresses,
    orders,
    wallets
)

app = FastAPI(
    title="Min Waraq API",
    description="Backend API for Min Waraq E-commerce Platform",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5501",
        "http://127.0.0.1:5501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

app.include_router(products.router)
app.include_router(categories.router)
app.include_router(occasions.router)
app.include_router(age_groups.router)
app.include_router(product_relations.router)
app.include_router(users.router)
app.include_router(cart.router)
app.include_router(addresses.router)
app.include_router(orders.router)
app.include_router(wallets.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Min Waraq API!",
        "status": "Running"
    }
