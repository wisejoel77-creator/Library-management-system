class Book:

    _id_counter = 1

    def __init__(self, title, author, genre):

        self.id = Book._id_counter
        Book._id_counter += 1

        self._title = title
        self.author = author
        self.genre = genre
        self.status = "available"

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):

        if not value:
            raise ValueError("Title cannot be empty")

        self._title = value

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "status": self.status
        }