import string
import random

def Project_10_password_generator():
    """Generate random passwords"""
    print("=== Password Generator ===")
    length = int(input("Enter password length: "))

    # Character options
    use_letters = input("Include letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if characters:
        password = ''.join(random.choice(characters) for _ in range(length))
        print(f"\nYour password: {password}")
    else:
        print(f"You must select at least one charater type!")
Project_10_password_generator()
