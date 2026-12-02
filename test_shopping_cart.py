import pytest
from card import ShoppingCart

def test_add_item_valid():
    cart = ShoppingCart()
    cart.add_item("Apple", 1.5, 2)
    assert cart.item_count() == 2
    assert cart.items[0]["name"] == "Apple"
    assert cart.items[0]["price"] == 1.5
    assert cart.items[0]["quantity"] == 2

def test_add_item_aggregates_quantity():
    cart = ShoppingCart()
    cart.add_item("Banana", 0.5, 1)
    cart.add_item("Banana", 0.5, 3)
    assert cart.item_count() == 4
    assert cart.items[0]["quantity"] == 4

@pytest.mark.parametrize("price", [-1, -0.01])
def test_add_item_invalid_price(price):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.add_item("Orange", price, 1)

@pytest.mark.parametrize("quantity", [0, -1])
def test_add_item_invalid_quantity(quantity):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.add_item("Orange", 1.0, quantity)

@pytest.mark.parametrize("name", ["", "   "])
def test_add_item_invalid_name(name):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.add_item(name, 1.0, 1)

def test_apply_discount_valid():
    cart = ShoppingCart()
    cart.add_item("Item", 100, 1)
    discounted = cart.apply_discount(20)
    assert discounted == 80

@pytest.mark.parametrize("percent", [-10, 150])
def test_apply_discount_invalid(percent):
    cart = ShoppingCart()
    cart.add_item("Item", 100, 1)
    with pytest.raises(ValueError):
        cart.apply_discount(percent)
