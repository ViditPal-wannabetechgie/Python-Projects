contact_book  = {}

while True:
    print("1.ADD CONTACT")
    print("2.SEARCH CONTACT")
    print("3.DELETE CONTACT")
    print("4.SHOW ALL CONTACT")
    print("5.EXIT")
    user_choice  = input("Enter your choice")

    if user_choice == "1":
        add_contact = input("Name the contact that you want to add")
        contact_number = input("Enter contact number")
        contact_book[add_contact] = contact_number

    elif user_choice == "2":
        search = input("Name a contact")
        if search in contact_book:
            print("Yes the contact exist..")
        else:
            print("The contact doesn't exist..")

    elif user_choice == "3":
        delete = input("Name a contact")
        if delete in contact_book:
            contact_book.pop(delete)
            print("The contact has been removed..")
        else:
            print("The contact doesn't exist...")

    elif user_choice == "4":
        for name, number in contact_book.items():
            print(f"{name}:{number}")


    elif user_choice == "5":
        print("Thanks for your time..")

    else:
        print("Invalid choice, TRY AGAIN")