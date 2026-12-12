books = []  # empty list to hold book titles

while True:  # keep showing the menu
    print("\n1. Add book")
    print("2. Show all books")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        title = input("Book title: ")
        books.append(title)  # add to the list
        print("Book added.")    
    elif choice == "2":
        for book in books:  # print one at a time
            print("-", book)
    elif choice == "3":
        break  # stop the loop
    else:
        print("Invalid choice.")