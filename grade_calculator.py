def Project_4_grade_calculator():
    """Calculator letter grade from percentage"""
    print("=== Grade Calculator ===")
    score = float(input("Enter your score (0-100): "))
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"     

    print(f"Your grade is: {grade}")

    if grade in ["A", "B", "C"]:
        print("You passed!")  
    else:
        print("You need to retake the course.") 
Project_4_grade_calculator()                          