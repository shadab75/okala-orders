from app.cart import delivery_fee, subtotal, total

MILK = {"sku": "milk-1l", "price": 62_000, "quantity": 2}
RICE = {"sku": "rice-5kg", "price": 410_000, "quantity": 1}


def test_subtotal_adds_every_item():
    assert subtotal([MILK, RICE]) == 534_000


def test_small_carts_pay_for_delivery():
    assert delivery_fee(124_000) == 35_000


def test_delivery_is_free_from_500k():
    assert delivery_fee(500_000) == 0


def test_total_includes_delivery():
    assert total([MILK]) == 159_000
