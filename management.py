account_list = []

while True:

    print("1.Create Account")
    print("2.Deposit Amount")
    print("3.Withdraw Amount")
    print("4.Check Balance")
    print("5.View all accounts")
    print("Exit")

    choice = (input("Enter your choice"))
    if choice == "1":
        name = input("Enter your name")
        amount = int(input("How much money you want to put in this account?"))
        my_dictionary = {"name" : name, "balance" : amount}
        account_list.append(my_dictionary)
    elif choice == "5":
        for item in account_list:
            print(f"Name : {item['name']}, amount : {item['balance']}")
    elif choice == "2":
        name = input("Enter account holder's name")
        for item in account_list:
            if item["name"] == name:
                print("Your account does exist")
                amount = int(input("How much money you want to depsit in this account?"))
                item["balance"] += amount
                print(f"You have successfully deposited {amount} in your bank account..")
    elif choice == "4":
        name = input("Enter account holder's name")
        for item in account_list:
            if item["name"] == name:
                print(f"Your current balance is : {item['balance']}")
    elif choice == "3":
        name = input("Enter account holder's name")
        for item in account_list:
            if item["name"] == name:
                print("You have account in this bank")
                amount = int(input("How much amount you want to withdraw?"))
                item["balance"] -= amount
                print(f"You have successfully withdrawn the {amount}")

    elif choice.lower() == "exit":
        print("Thank you for using our bank!")
        break

    else:
        print("TRY AGAIN: INVALID OPTION")