class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    @property
    def id(self):
        return self.user_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or ".com" not in value:
            raise ValueError("Email must contain '@' and '.com'.")
        self._email = value.strip()

    def to_dict(self):
        return {"id": self.user_id, "name": self.name, "email": self.email}