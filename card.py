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

    def remove_item(self, name, quantity=None):
        # Find the item in the cart
        for index, item in enumerate(self.items):
            if item["name"] == name:
                if quantity is None:
                    # Remove the item completely
                    del self.items[index]
                    return
                # Quantity provided
                if quantity <= 0:
                    raise ValueError("Quantity must be positive")
                item["quantity"] -= quantity
                if item["quantity"] <= 0:
                    del self.items[index]
                return
        # Item not found
        raise KeyError(name)

    def total(self):
        amount = 0
        for item in self.items:
            amount += item["price"]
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
