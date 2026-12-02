import pytest
from card import ShoppingCart

def test_total_single_item():
    cart = ShoppingCart()
    cart.add_item("apple", 2.0)
    assert cart.total() == 2.0

def test_total_multiple_quantity():
    cart = ShoppingCart()
    cart.add_item("banana", 1.5, quantity=3)
    assert cart.total() == 4.5

def test_total_multiple_items():
    cart = ShoppingCart()
    cart.add_item("apple", 2.0, quantity=2)
    cart.add_item("banana", 1.0, quantity=3)
    assert cart.total() == 2.0*2 + 1.0*3
