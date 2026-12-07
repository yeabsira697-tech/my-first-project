class BookNotFoundError(Exception):
    pass

class BookAlreadyBorrowedError(Exception):
    pass

class InvalidBorrowerError(Exception):
    pass


class Library:
    def __init__(shelf):
        shelf.books = {
            101: {"title": "Python Programming", "available": True},
            102: {"title": "Data Structure", "available": True},
            103: {"title": "Machine Learning", "available": False},
            104: {"title": "Database Systems", "available": True},
            105: {"title": "Cyber Security", "available": False},
            106: {"title": "Cloud Computing", "available": True},
            107: {"title": "Web Development", "available": False},
            108: {"title": "Artificial Intelligence", "available": True},
            109: {"title": "Algorithms", "available": True},
            110: {"title": "Operating Systems", "available": True},
            111: {"title": "Computer Networks", "available": True},
            112: {"title": "Software Engineering", "available": False},
        }

    def show_books(shelf):
        for book_id in shelf.books:
            if shelf.books[book_id]["available"]:
                status = "Available"
            else:
                status = "Borrowed"
            print(book_id, shelf.books[book_id]["title"], "-", status)

    def borrow_book(shelf, borrower, book_id):
        if borrower == "":
            raise InvalidBorrowerError
        if book_id not in shelf.books:
            raise BookNotFoundError
        if not shelf.books[book_id]["available"]:
            raise BookAlreadyBorrowedError

        shelf.books[book_id]["available"] = False
        print(borrower, "borrowed", shelf.books[book_id]["title"])

library = Library()
library.show_books()

while True:
    try:
        borrower = input("Enter borrower name: ").strip()
        choice = int(input("Choose a book ID: "))
        library.borrow_book(borrower, choice)
        break 

    except ValueError:
        print("Error: Please enter a number! Try again.\n")
    except InvalidBorrowerError:
        print("Error: Invalid borrower! Try again.\n")
    except BookNotFoundError:
        print("Error: This book is not found! Try again.\n")
    except BookAlreadyBorrowedError:
        print("Error: This book is already borrowed! Try again.\n")

print("Thanks for using our system!")
