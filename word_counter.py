def Project_9_word_counter():
    """Count words and characters in text"""
    print("=== Word Counter ===")
    text = input("Enter your text: ")

    words = text.split()
    word_count = len(words)
    char_count = len(text)
    char_no_spaces = len(text.replace("" , ""))

    print(f"\nWords: {word_count}")
    print(f"Characters (with spaces): {char_count}")
    print(f"Characters (without spaces): {char_no_spaces}")

    #Count each word
    word_freq = {}
    for word in words:
        word_lower = word.lower()
        word_freq[word_lower] = word_freq.get(word_lower, 0) + 1

    print("\nWord Frequency:")
    for word, count in word_freq.items():
        print(f"{word}: {count}")
Project_9_word_counter()