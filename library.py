book = []

while True:
    print("1.Add Book")
    print("2.Remove Book")
    print("3.Show Books")
    print("4.Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        choice_max= input("Which book you want to add?")
        book.append(choice_max)

    elif choice == "2":
        choice_max = input("Which book you want to remove?")
        if choice_max in book:
            print("It is availaible")
            book.remove(choice_max)
        else:
            print("It is not availaible")
    
    elif choice == "3":
        print(f"The total books collection {book}")

    elif choice == "4":
        print("Exit")
        break

    
    else:
        print("TRY AGAIN")