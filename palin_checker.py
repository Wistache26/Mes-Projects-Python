def Project_11_palindrome_checker():
    """Check if a word/phrase is palindrome"""
    print("=== Paloindrome Chercker ===")
    text = input("Enter a word or phrase: ")

    # Remove spaces and convert to lowercase
    cleaned = text.replace("" , "").lower()

    if cleaned == cleaned[::-1]:
        print(f"'{text}' is a palindrome! ✓")
    else:
        print(f"'{text}' is not a palindrome.")
Project_11_palindrome_checker()