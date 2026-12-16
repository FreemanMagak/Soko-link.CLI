from models.user import User


class Buyer(User):
    def __init__(self, user_id, name, email, listing_ids=None):
        super().__init__(user_id, name, email)
        self.listing_ids = listing_ids or []