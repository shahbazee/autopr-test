class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        for item in self.items:
            if item["name"] == name:
                item["quantity"] += quantity
                return
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name):
        self.items = [item for item in self.items if item["name"] != name]

    def total(self):
        """Calculate total price of all items in the cart."""
        amount = 0
        for item in self.items:
            amount += item["price"] * item["quantity"]
        return amount

    def apply_discount(self, percent):
        amount = self.total()
        discount = amount * percent / 100
        return amount - discount

    def item_count(self):
        count = 0
        for item in self.items:
            count += item["quantity"]
        return count

    def clear(self):
        self.items = []


def calculate_receipt(cart: ShoppingCart, tax_rate: float = 0.0):
    if not cart.items:
        raise ValueError("Cart is empty")
    subtotal = round(cart.total(), 2)
    tax = round(subtotal * tax_rate, 2)
    grand_total = round(subtotal + tax, 2)
    return {
        "subtotal": subtotal,
        "tax": tax,
        "grand_total": grand_total,
        "items_count": cart.item_count(),
    }
