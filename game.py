import random

choices = ["stone", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)

def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

def play_round():
    user = input("Enter stone/paper/scissors: ").lower()

    if user not in choices:
        print("Invalid choice!")
        return

    computer = get_computer_choice()

    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")

    result = get_winner(user, computer)

    if result == "draw":
        print("It's a Draw!")
    elif result == "user":
        print("You Win!")
    else:
        print("Computer Wins!")