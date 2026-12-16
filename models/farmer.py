
from models.user import User


class Farmer(User):
    def __init__(self, user_id, name, email, location):
        super().__init__(user_id, name, email)
        self.location = location

    def to_dict(self):
        data = super().to_dict()
        data['location'] = self.location
        return data

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["name"], d["email"], d["location"])