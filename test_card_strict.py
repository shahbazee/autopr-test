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

def test_negative_price_raises():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="Price cannot be negative"):
        cart.add_item("Apple", -1.0, quantity=1)

def test_nonpositive_quantity_raises():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="Quantity must be positive"):
        cart.add_item("Apple", 1.0, quantity=0)

def test_negative_quantity_raises():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="Quantity must be positive"):
        cart.add_item("Apple", 1.0, quantity=-5)
