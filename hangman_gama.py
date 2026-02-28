import random
def Project_16_hangman():
    """Classic Hangman game"""
    words = ["python", "programing", "computer", "algorithm", "developer"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = set()

    print("=== Hangman Game ===")

    while attempts > 0 and "_" in guessed:
        print(f"\nWord: {' '.join(guessed)}")
        print(f"Attempts left: {attempts}")
        print(f"Used letters: {', '.join(sorted(used_letters))}")

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("PLease enter a single letter!")
            continue

        if guess in used_letters:
            print("You already guessed that letter!")
            continue

        used_letters.add(guess)

        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print("✓ Correct!")
        else:
            attempts -= 1
            print("xwrong!")

    if "_" not in guessed:
        print(f"\n🎉 you won! The word was: {word}")
    else:
        print(f"\n💀 Game over! The word was: {word}" )
Project_16_hangman()