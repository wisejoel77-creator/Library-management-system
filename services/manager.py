from models.book import Book
from models.member import Member
from models.loan import Loan

class LibraryManager:

    def __init__(self):

        self.books = []
        self.members = []
        self.loans = []

        self.current_user = None

    def create_book(
        self,
        title,
        author,
        genre
    ):
        book = Book(
            title,
            author,
            genre
        )

        self.books.append(book)

    def create_member(
        self,
        name,
        email,
        membership
    ):
        member = Member(
            name,
            email,
            membership
        )

        self.members.append(member)

    def borrow_book(
        self,
        book_id,
        member_id,
        due_date
    ):

        loan = Loan(
            book_id,
            member_id,
            due_date
        )

        self.loans.append(loan)

    def list_books(self):

        for book in self.books:
            print(
                book.id,
                book.title,
                book.status
            )