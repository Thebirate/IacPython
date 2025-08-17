from database import (
    create_book,
    delete_book,
    get_all_books,
    get_book_by_id,
    get_book_by_title,
    update_book,
    get_db,
)


def main_menu():
    """Displays the main menu and handles user input."""
    db = next(get_db())
    while True:
        print("\n--- Book Management System ---")
        print("1. View all books")
        print("2. Add a new book")
        print("3. Update a book")
        print("4. Delete a book")
        print("5. Find a book by ID")
        print("6. Find a book by title")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            books = get_all_books(db)
            if not books:
                print("No books found.")
            for book in books:
                print(f"{book.id}: {book.title} by {book.author}")
        elif choice == '2':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            create_book(db, title, author)
            print("Book created.")
        elif choice == '3':
            book_id = int(input("Enter book ID to update: "))
            new_title = input("Enter new title (or press Enter to skip): ")
            new_author = input("Enter new author (or press Enter to skip): ")
            update_book(db, book_id, new_title or None, new_author or None)
            print("Book updated.")
        elif choice == '4':
            book_id = int(input("Enter book ID to delete: "))
            delete_book(db, book_id)
            print("Book deleted.")
        elif choice == '5':
            book_id = int(input("Enter book ID to find: "))
            book = get_book_by_id(db, book_id)
            if book:
                print(f"{book.id}: {book.title} by {book.author}")
            else:
                print("Book not found.")
        elif choice == '6':
            title = input("Enter book title to find: ")
            book = get_book_by_title(db, title)
            if book:
                print(f"{book.id}: {book.title} by {book.author}")
            else:
                print("Book not found.")
        elif choice == '7':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()