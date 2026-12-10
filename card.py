class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        for item in self.items:
            if item["name"] == name:
                item["quantity"] += quantity
                return
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name):
        self.items = [item for item in self.items if item["name"] != name]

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

    def get_most_expensive_item(self):
        if not self.items:
            return None
        most = max(self.items, key=lambda i: i["price"])
        return most["name"]


def calculate_receipt(cart: ShoppingCart, tax_rate: float = 0.0):
    if not cart.items:
        raise ValueError("Cart is empty")
    subtotal = sum(item["price"] * item["quantity"] for item in cart.items)
    tax = subtotal * tax_rate
    grand_total = subtotal + tax
    items_count = sum(item["quantity"] for item in cart.items)
    return {
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "grand_total": round(grand_total, 2),
        "items_count": items_count,
    }
