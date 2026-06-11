from models.book import Book

def test_book_creation():

    book = Book(
        "doll house",
        "Joel",
        "Anime"
    )

    assert book.title == "doll house"
    assert book.author == "Joel"
    assert book.genre == "Anime"