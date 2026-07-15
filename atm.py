initial_balance = 5000
running = True

while running == True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    option = int(input("\nChoose the option between 1 and 4: "))

    if option == 1:
        print(f"\nThe initial balance is {initial_balance}")
        input("\nPress Enter to return to menu...")  # <--- THIS WILL FREEZE THE SCREEN FOR YOU

    elif option == 2:
        deposit_money = int(input("How much money you want to deposit? : "))
        initial_balance = initial_balance + deposit_money
        print(f"Your account has total amount of {initial_balance}")
        input("\nPress Enter to return to menu...")  # <--- FREEZE

    elif option == 3:
        withdraw_money = int(input("How much money you want to withdraw? : "))
        if withdraw_money > initial_balance:
            print("Sapne dekhna acchi baat")
        else:
            print("Your request has been accepted")
            initial_balance = initial_balance - withdraw_money
            print(f"You have withdrawn an amount of {withdraw_money} and you are left with {initial_balance}")
        input("\nPress Enter to return to menu...")  # <--- FREEZE

    elif option == 4: 
        print("You have gone exit")
        running = False

    else:
        print("\nInvalid Option : Please Try Again (Choose 1, 2, 3, or 4)")
        input("\nPress Enter to return to menu...")