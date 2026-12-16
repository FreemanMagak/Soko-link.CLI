
from models.user import User


class Farmer(User):
    def __init__(self, user_id, name, email, location):
        super().__init__(user_id, name, email)
        self.location = location