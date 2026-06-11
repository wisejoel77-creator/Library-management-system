from services.manager import LibraryManager
from cli.menus import show_menu

def run_cli():

    manager = LibraryManager()

    while True:

        show_menu()

        choice = input(
            "Choose option: "
        )

        if choice == "1":

            title = input("Title: ")
            author = input("Author: ")
            genre = input("Genre: ")

            manager.create_book(
                title,
                author,
                genre
            )

        elif choice == "2":

            manager.list_books()

        elif choice == "5":
            break