import storage
from models.farmer import Farmer
from models.buyer import Buyer
from models.listing import Listing
from models.order import Order


class Manager:
    def __init__(self):
        data = storage.load()
        self.farmers = [
            Farmer.from_dict(d) for d in data.get("farmers", [])]
        self.buyers = [
            Buyer.from_dict(d) for d in data.get("buyers", [])]
        self.listings = [
            Listing.from_dict(d) for d in data.get("listings", [])]
        self.orders = [
            Order.from_dict(d) for d in data.get("orders", [])]

    def save(self):
        storage.save({
            "farmers": [f.to_dict() for f in self.farmers],
            "buyers": [b.to_dict() for b in self.buyers],
            "listings": [li.to_dict() for li in self.listings],
            "orders": [o.to_dict() for o in self.orders]
        })

    def new_id(self, items):
        return max([i.id for i in items], default=0) + 1

    def find(self, items, item_id):
        for item in items:
            if item.id == item_id:
                return item
        raise ValueError("ID not found.")

    def find_owned_listing(self, farmer_id, listing_id):
        self.find(self.farmers, farmer_id)
        listing = self.find(self.listings, listing_id)
        if listing.farmer_id != farmer_id:
            raise ValueError("Only the farmer who owns "
                             "this listing can do that.")
        return listing

    def add_farmer(self, name, email, location):
        if location.strip() == "":
            raise ValueError("Location cannot be empty.")
        farmer = Farmer(
            self.new_id(self.farmers), name, email, location.strip()
        )
        self.farmers.append(farmer)
        self.save()

    def add_buyer(self, name, email, business_type):
        buyer = Buyer(self.new_id(self.buyers), name, email, business_type)
        self.buyers.append(buyer)
        self.save()

    def add_listing(self, farmer_id, crop, quantity, price):
        self.find(self.farmers, farmer_id)
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        listing = Listing(
            self.new_id(self.listings), farmer_id, crop, quantity, price
        )
        self.listings.append(listing)
        self.save()

    def update_price(self, farmer_id, listing_id, price):
        listing = self.find_owned_listing(farmer_id, listing_id)
        listing.price = price
        self.save()

    def delete_listing(self, farmer_id, listing_id):
        listing = self.find_owned_listing(farmer_id, listing_id)
        self.listings.remove(listing)
        self.orders = [o for o in self.orders if o.listing_id != listing_id]
        self.save()

    def place_order(self, buyer_id, listing_id, quantity):
        self.find(self.buyers, buyer_id)
        listing = self.find(self.listings, listing_id)
        order = Order(
            self.new_id(self.orders), buyer_id, listing_id,
            quantity, quantity * listing.price
        )
        if quantity > listing.quantity:
            raise ValueError(f"Only {listing.quantity}Kg available.")
        listing.quantity = listing.quantity - quantity
        self.orders.append(order)
        self.save()
        return order

    def orders_for_buyer(self, buyer_id):
        self.find(self.buyers, buyer_id)
        return [o for o in self.orders if o.buyer_id == buyer_id]

    def orders_for_farmer(self, farmer_id):
        self.find(self.farmers, farmer_id)
        my_listing_ids = [
            li.id for li in self.listings if li.farmer_id == farmer_id
        ]
        return [o for o in self.orders if o.listing_id in my_listing_ids]