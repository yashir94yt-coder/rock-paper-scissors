# rock paper scissor game

import random

maindict = ("rock", "paper", "scissor")

computer = random.choice(maindict)

youchoose = input("Enter your choice: ").lower()

if youchoose not in maindict:
    print("Invalid choice!")

else:
    you = youchoose

    print("You choose:", you)
    print("Computer choose:", computer)

    if computer == you:
        print("It's a draw")

    elif computer == "rock" and you == "paper":
        print("You win!")

    elif computer == "paper" and you == "rock":
        print("Computer wins!")

    elif computer == "paper" and you == "scissor":
        print("You win!")

    elif computer == "scissor" and you == "paper":
        print("Computer wins!")

    elif computer == "rock" and you == "scissor":
        print("Computer wins!")

    elif computer == "scissor" and you == "rock":
        print("You win!")