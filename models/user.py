from models.person import Person

class User(Person):

    def __init__(self, name, email, password_hash, role):
        super().__init__(name, email)

        self.password_hash = password_hash
        self.role = role

    def to_dict(self):
        data = super().to_dict()

        data.update({
            "password_hash": self.password_hash,
            "role": self.role
        })

        return data