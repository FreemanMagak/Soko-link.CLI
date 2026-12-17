import unittest
from contextlib import redirect_stdout
from io import StringIO

from models.buyer import Buyer
from models.farmer import Farmer
from models.listing import Listing
from models.order import Order
from manager import Manager
from cli import view_listings


class ModelTest(unittest.TestCase):
    def test_user_name_and_id_properties(self):
        farmer = Farmer(1, " Amina ", "amina@example.com", "Nairobi")

        self.assertEqual(farmer.id, 1)
        self.assertEqual(farmer.name, "Amina")
        self.assertEqual(farmer.to_dict()["name"], "Amina")

    def test_listing_and_order_ids(self):
        listing = Listing(3, 1, "Maize", 10, 50)
        order = Order(4, 2, 3, 5, 250)

        self.assertEqual(listing.id, 3)
        self.assertEqual(order.id, 4)

    def test_empty_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Name cannot be empty"):
            Buyer(1, " ", "buyer@example.com", "Shop")


class ListingViewTest(unittest.TestCase):
    def test_view_listings_shows_available_items(self):
        manager = Manager()
        manager.farmers = [Farmer(1, "Amina", "amina@example.com", "Nairobi")]
        manager.listings = [
            Listing(1, 1, "Maize", 100, 50),
            Listing(2, 1, "Rice", 0, 60),
        ]

        output = StringIO()
        with redirect_stdout(output):
            view_listings(manager)

        text = output.getvalue()
        self.assertIn("Available listings:", text)
        self.assertIn("[1] Maize - 100kg at KES 50/kg", text)
        self.assertNotIn("Rice", text)


if __name__ == "__main__":
    unittest.main()
