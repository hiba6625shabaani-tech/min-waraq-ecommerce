from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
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
