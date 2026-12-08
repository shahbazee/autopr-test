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

    def clear(self):
        self.items = []

def calculate_receipt(cart: ShoppingCart, tax_rate: float = 0.0):
    if cart.item_count() == 0:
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
