class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        for item in self.items:
            if item["name"] == name:
                item["quantity"] += quantity
                return
        self.items.append(
            {"name": name, "price": price, "quantity": quantity}
        )

    def remove_item(self, name):
        self.items = [
            item for item in self.items if item["name"] != name
        ]

    def total(self):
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

    def get_most_expensive_item(self):
        if not self.items:
            return None
        max_item = max(self.items, key=lambda i: i["price"])
        return max_item["name"]

    def clear(self):
        self.items = []

def calculate_receipt(cart: ShoppingCart, tax_rate: float = 0.0):
    if not isinstance(cart, ShoppingCart):
        raise TypeError("cart must be a ShoppingCart instance")
    if not (0 <= tax_rate <= 1):
        raise ValueError("tax_rate must be between 0 and 1")
    if not cart.items:
        raise ValueError("Cart is empty")
    subtotal = cart.total()
    tax = round(subtotal * tax_rate, 2)
    grand_total = round(subtotal + tax, 2)
    return {
        "subtotal": round(subtotal, 2),
        "tax": tax,
        "grand_total": grand_total,
        "items_count": cart.item_count(),
    }
