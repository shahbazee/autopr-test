import pytest
from card import ShoppingCart

def test_empty_cart_total():
    cart = ShoppingCart()
    assert cart.total() == 0
