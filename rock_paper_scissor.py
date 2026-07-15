import random
options = ["rock","paper","scissors"]
while True:
    choice = input("Enter your choice").lower().strip()
    if choice == "quit":
        print("Thanks for joining this game")
        break

    computer_choice = random.choice(options).lower()
    if computer_choice == choice:
        print("The game is tied....")


    elif( computer_choice == "paper" and choice == "scissors" or
      computer_choice == "scissors" and choice == "rock" or
     computer_choice == "rock" and choice == "paper"
     ):
     print("You win.....")
    
    else:
       print("Computer Wins.....")
    