class Listing:
    def __init__(self, listings_id, farmer_id, crop, price, buyer_ids=None):
        self.listings_id = listings_id
        self.farmer_id = farmer_id
        self.crop = crop
        self.price = price
        self.buyer_ids = buyer_ids or []