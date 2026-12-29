from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Fuchka Express",
    version="1.0.0"
)

MENU = [
    {
        "id": 1,
        "name": "Classic Fuchka",
        "price": 80
    },
    {
        "id": 2,
        "name": "Doi Fuchka",
        "price": 100
    },
    {
        "id": 3,
        "name": "Spicy Fuchka",
        "price": 90
    }
]

FLAVORS = [
    "Classic",
    "Spicy",
    "Sweet",
    "Doi"
]


class Order(BaseModel):
    customer_name: str = Field(min_length=2, max_length=50)
    flavor: str
    quantity: int = Field(gt=0, le=20)


@app.get("/")
def home():
    return {
        "message": "Welcome to Fuchka Express"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/menu")
def get_menu():
    return MENU


@app.get("/flavors")
def get_flavors():
    return FLAVORS


@app.post("/orders")
def create_order(order: Order):

    if order.flavor not in FLAVORS:
        raise HTTPException(
            status_code=400,
            detail="Invalid flavor"
        )

    return {
        "message": "Order created successfully",
        "customer": order.customer_name,
        "flavor": order.flavor,
        "quantity": order.quantity
    }


@app.get("/menu/{item_id}")
def get_menu_item(item_id: int):

    for item in MENU:
        if item["id"] == item_id:
            return item

    raise HTTPException(
        status_code=404,
        detail="Menu item not found"
    )

