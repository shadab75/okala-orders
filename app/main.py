from fastapi import FastAPI
from pydantic import BaseModel

from app.cart import delivery_fee, subtotal

app = FastAPI(title="Okala Orders")


class Item(BaseModel):
    sku: str
    price: int
    quantity: int


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/cart/total")
def cart_total(items: list[Item]) -> dict:
    rows = [item.model_dump() for item in items]
    amount = subtotal(rows)
    fee = delivery_fee(amount)
    return {"subtotal": amount, "delivery": fee, "total": amount + fee}
