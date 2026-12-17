class Listing:
    def __init__(self, listings_id, farmer_id, crop, quantity, price):
        self.listings_id = listings_id
        self.farmer_id = farmer_id
        self.crop = crop
        self.quantity = quantity
        self.price = price

    @property
    def id(self):
        return self.listings_id

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value

    def to_dict(self):
        return {
            "id": self.listings_id,
            "farmer_id": self.farmer_id,
            "crop": self.crop,
            "quantity": self.quantity,
            "price": self.price
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["farmer_id"], 
                   d["crop"], d["quantity"], 
                   d["price"])