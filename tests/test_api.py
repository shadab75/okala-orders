from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_cart_total():
    items = [{"sku": "milk-1l", "price": 62000, "quantity": 2}]
    assert client.post("/cart/total", json=items).json() == {
        "subtotal": 124000,
        "delivery": 35000,
        "total": 159000,
    }
