import random
def Project_17_rock_paper_scissors():
    """Play Rock Paper Scissors againts the computer"""
    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0

    print("=== Rock Paper Scissors ===")

    while True:
        print(f"\nScore - you: {player_score} | Computer: {computer_score}")
        player = input("Chooser (rock/paper/scissors) or 'quit': ").lower()

        if player == 'quit':
            break

        if player not in choices:
            print("Invalid choice!")
            continue

        computer = random.choice(choices)
        print(f"Computer chose: {computer}")

        if player == computer:
            print("It's a tie!")
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

    print(f"\nFinal score - you: {player_score} | Computer: {computer_score}")
Project_17_rock_paper_scissors()