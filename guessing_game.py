import random

def Project_5_guessing_game():
    print("=== Number Guessig Game ===")
    number = random.randint(1, 100)
    attempts = 0

    print("I'm thinking of a number between 1 and 100")

    while True:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess < number:
            print("Too low! Try again:")
        elif guess > number:
            print("Too high! Try again:")
        else:
            print(f"Correct! You got it in {attempts} attempts!")
            break
Project_5_guessing_game()