class Loan:

    _id_counter = 1

    def __init__(self, book_id, borrower_id, due_date):

        self.id = Loan._id_counter
        Loan._id_counter += 1

        self.book_id = book_id
        self.borrower_id = borrower_id
        self.due_date = due_date
        self.returned = False

    def to_dict(self):
        return {
            "id": self.id,
            "book_id": self.book_id,
            "borrower_id": self.borrower_id,
            "due_date": self.due_date,
            "returned": self.returned
        }