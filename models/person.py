class Person:
    _id_counter = 1

    def __init__(self, name, email):
        self.id = Person._id_counter
        Person._id_counter += 1

        self.name = name
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }