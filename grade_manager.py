class student:
    def __init__(self, name):
        self.name = name
        self.grade = []

    def add_grade(self, grade):
        self.grade.append(grade)

    def get_average(self):
        if self.grades:
            return sum(self.grades) / len(self.grades)
        return 0
    
    def get_letter_grade(self):
        avg = self.get_average()
        if avg >= 90: return "A"
        elif avg >= 80: return "B"
        elif avg >= 70: return "C"
        elif avg >= 60: return "D"
        else: return "F"

def project_21_grade_manager():
    """Manage student grades"""
    students = {}

    while True:
        print("\n=== Student Grade Manager ===")
        print("1. Add student")
        print("2. Add grade")
        print("3. View student info")
        print("4. View all students")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Student name: ")
            students[name] = student(name)
            print("✓ Grade added!")

        elif choice == "2":
            name = input("Student name: ")
            if name in students:
                grade = float(input("Enter grade: "))
                students[name].add_grade(grade)
                print("✓ Grade added!")
            else:
                print("Student not found!")

        elif choice == "3":
            name = input("Student name: ")
            if name in students:
                student = students[name]
                print(f"\nName: {student.name}")
                print(f"Grades: {student.grades}")
                print(f"Average: {student.get_average():.2f}")
                print(f"Letter Grade: {student.get_letter_grade()}")
            else:
                print("Student not found!")

        elif choice == "4":
            print("\nAll Students:")
            for name, student in students.items():
                print(f"{name}: Avg={student.get_average():.2f}, Grade={student.get_letter_grade()}")

        elif choice == "5":
            break
project_21_grade_manager()
