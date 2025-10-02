import random

options = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

while True:
    print("Choose rock, paper, or scissors. Type 'quit' to stop.")
    user_choice = input()
    
    if user_choice == "quit":
        print("Thanks for playing!")
        print("Final scores - You:", user_score, "Computer:", computer_score)
        break

    if user_choice != "rock" and user_choice != "paper" and user_choice != "scissors":
        print("Invalid choice, try again.")
        continue
    
    computer_choice = random.choice(options)
    print("You chose:", user_choice)
    print("Computer chose:", computer_choice)
    
    if user_choice == computer_choice:
        print("It's a tie!")
    else:
        if user_choice == "rock":
            if computer_choice == "scissors":
                print("You win!")
                user_score = user_score + 1
            else:
                print("You lose!")
                computer_score = computer_score + 1
        if user_choice == "paper":
            if computer_choice == "rock":
                print("You win!")
                user_score = user_score + 1
            else:
                print("You lose!")
                computer_score = computer_score + 1
        if user_choice == "scissors":
            if computer_choice == "paper":
                print("You win!")
                user_score = user_score + 1
            else:
                print("You lose!")
                computer_score = computer_score + 1
    
    print("Score - You:", user_score, "Computer:", computer_score)
    print()# Task-4
CODSOFT
