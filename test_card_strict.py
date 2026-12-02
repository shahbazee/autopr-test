import pytest
from card import ShoppingCart, calculate_receipt


def test_receipt_format():
    cart = ShoppingCart()
    cart.add_item("Book", 12.50, quantity=2)
    receipt = calculate_receipt(cart, tax_rate=0.08)
    assert receipt == {
        "subtotal": 25.00,
        "tax": 2.00,
        "grand_total": 27.00,
        "items_count": 2,
    }

def test_empty_cart_receipt():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="Cart is empty"):
        calculate_receipt(cart)
