class Order:
    def __init__(self, order_id, buyer_id, listing_id, quantity, total):
        self.order_id = order_id
        self.buyer_id = buyer_id
        self.listing_id = listing_id
        self.quantity = quantity
        self.total = total

    @property
    def id(self):
        return self.order_id

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value <= 0:
            raise ValueError("Quantity cannot be zero or negative.")
        self._quantity = value

    def to_dict(self):
        return {
            "id": self.order_id,
            "buyer_id": self.buyer_id,
            "listing_id": self.listing_id,
            "quantity": self.quantity,
            "total": self.total
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["buyer_id"], d["listing_id"],
                   d["quantity"], d["total"])