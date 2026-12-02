class ShoppingCart:
    def __init__(self):
        self.items = []
        self._coupon_code = None
        self._final_total = None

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
            amount += item["price"]
        return amount

    def apply_discount(self, percent):
        amount = self.total()
        discount = amount * percent / 100
        return amount - discount

    def apply_coupon(self, code):
        """Apply a coupon code and store the final total.

        Supported codes:
            SAVE10 – 10% off
            SAVE20 – 20% off
            FLAT5  – $5 off (total cannot go below 0)
        """
        total = self.total()
        if code == "SAVE10":
            final = total * 0.90
        elif code == "SAVE20":
            final = total * 0.80
        elif code == "FLAT5":
            final = max(total - 5, 0)
        else:
            raise ValueError("Invalid coupon code")
        self._coupon_code = code
        self._final_total = final
        return final

    def final_total(self):
        """Return the total after any applied coupon, or the regular total if none."""
        return self._final_total if self._final_total is not None else self.total()

    def item_count(self):
        count = 0
        for item in self.items:
            count += item["quantity"]
        return count

    def clear(self):
        self.items = []
        self._coupon_code = None
        self._final_total = None


def card(cart):
    """Return a dictionary representation of the cart, including final_total.

    The dictionary contains the list of items, the raw total, and the final_total
    after any coupon has been applied.
    """
    result = {
        "items": cart.items,
        "total": cart.total(),
        "final_total": cart.final_total(),
    }
    return result
