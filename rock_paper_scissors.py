import random

print("Welcome to the Rock, Paper Scissors game!")
user_choice = input("Enter rock, paper, or scissors: ").lower()

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print(f"You chose: {user_choice}")
print(f"Computer chose: {computer_choice}")

if user_choice not in choices:
    print("Invalid choice! Please enter rock, paper, or scissors.")
elif user_choice == computer_choice:
    print("It's a tie!")
elif (user_choice == "rock" and computer_choice == "scissors") or \
     (user_choice == "paper" and computer_choice == "rock") or \
     (user_choice == "scissors" and computer_choice == "paper"):
    print("You win!")
else:
    print("You lose!")