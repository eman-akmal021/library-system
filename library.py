def add_book(books):
    title = input("Book title: ")
    books.append(title)
    print("Book added.")


def show_books(books):
    if not books:
        print("No books yet.")
    for book in books:
        print("-", book)


def main():
    books = []

    while True:
        print("\n1. Add book")
        print("2. Show all books")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_books(books)
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()