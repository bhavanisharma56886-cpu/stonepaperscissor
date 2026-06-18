# DESIGN ROCK ,PAPER ,SCISSOR GAME
# ALLOW THE USER CHOICE'S RANDOMLY USING RANDOM MODULE
# COMPARE BOTH CHOICES AND DECLARE --- WIN AND TIE
# ALLOW THE  THE USER TO PLAY MULTIPLE RECORDS AND EXIT GAME

import random
def check_winner(user, computer):
    if user == computer:
        return "It's a Tie!"

    elif (user == "rock" and computer == "scissors") or  (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
        return "You Win!"

    else:
        return "Computer Wins!"

print("^^^^^^^^^ROCK PAPER SCISSORS GAME^^^^^^^^")

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thanks for playing!")
        break

    if choice == "1":
        user_choice = "rock"
    elif choice == "2":
        user_choice = "paper"
    elif choice == "3":
        user_choice = "scissors"
    else:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(["rock", "paper", "scissors"])

    print("\nYour choice:", user_choice)
    print("Computer choice:", computer_choice)
    result = check_winner(user_choice, computer_choice)

    print(result)
    


