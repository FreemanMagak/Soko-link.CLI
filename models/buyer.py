from models.user import User


class Buyer(User):
    def __init__(self, user_id, name, email, business_type):
        super().__init__(user_id, name, email)
        self.business_type = business_type

    def to_dict(self):
        data = super().to_dict()
        data['business_type'] = self.business_type
        return data

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["name"], d["email"], d["business_type"])