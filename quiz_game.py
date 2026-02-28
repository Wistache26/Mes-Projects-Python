def Project_12_quiz_game():
    """Interactive quiz game"""
    questions = {
        "What is the capital of France?": "Paris",
        "What is 2 + 2?": "4",
        "What color is the sky?": "Blue",
        "How many continents are there?": "7"
    }

    score = 0
    total = len(questions)

    print("=== Quiz Game ===")
    print("Answer the following questions:\n")

    for question, correct_answer in questions.items():
        answer = input(question + " ")
        if answer.lower() == correct_answer.lower():
            print("✓ Correct!\n")
            score += 1
        else:
            print(f"x Wrong! The answer is: {correct_answer}\n")

    print(f"YOur score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")
Project_12_quiz_game()