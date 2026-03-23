import random

moves = ["rock", "paper", "scissors"]

computer = random.choice(moves)

player = input("Rock, paper, or scissors?: ").lower()

if player not in moves:
    print(f"'{player}' is not a valid move choice. Please choose one of the three options provided.")
else:
    print(f"You chose {player}")
    print(f"Computer chose {computer}")


    if player == computer:
        print("It's a tie!")
    elif (
        (player == "rock" and computer == "scissors") or 
        (player == "paper" and computer == "rock") or 
        (player == "scissors" and computer == "paper")
    ):
        print("You win!")   
    else:
        print("You lose!")

    print("Thanks for playing!")