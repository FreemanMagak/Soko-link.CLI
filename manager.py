import storage
from models.farmer import Farmer
from models.buyer import Buyer
from models.listing import Listing
from models.order import Order


class Manager:
    def __init__(self):
        data = storage.load()
        self.farmers = [Farmer.from_dict(d) for d in data.get("farmers", [])]
        self.buyers = [Buyer.from_dict(d) for d in data.get("buyers", [])]
        self.listings = [Listing.from_dict(d) for d in data.get("listings", [])]
        self.orders = [Order.from_dict(d) for d in data.get("orders", [])]