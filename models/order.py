class Order:
    def __init__(self, order_id, buyer_id, listing_id, quantity, total):
        self.order_id = order_id
        self.buyer_id = buyer_id
        self.listing_id = listing_id
        self.quantity = quantity
        self.total = total