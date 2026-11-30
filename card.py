class ShoppingCart:
    def __init__(self, sticky=False):
        self.items = []
        self.sticky = sticky

    def set_sticky(self, sticky: bool):
        """Enable or disable sticky mode.
        When sticky mode is enabled, calling clear() will not remove items.
        """
        self.sticky = sticky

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
        if not self.sticky:
            self.items = []
