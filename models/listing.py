class Listing:
    def __init__(self, listings_id, farmer_id, crop, quantity, price):
        self.listings_id = listings_id
        self.farmer_id = farmer_id
        self.crop = crop
        self.quantity = quantity
        self.price = price

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = value