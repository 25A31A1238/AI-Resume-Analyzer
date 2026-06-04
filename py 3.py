books = []

while True:
    print("\n1.Add Book")
    print("2.View Books")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        title = input("Book Title: ")
        books.append(title)

    elif choice == "2":
        for book in books:
            print(book)

    elif choice == "3":
        break