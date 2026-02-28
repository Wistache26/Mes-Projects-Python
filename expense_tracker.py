def Project_13_expense_tracker():
    """Track daily expenses"""
    expenses = []

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expenses")
        print("2. View all expenses")
        print("3. View total")
        print("4. View by category")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            description = input("Description: ")
            amount = float(input("Amount: $"))
            category = input("Category (food/transport/entertainment/other): ")

            expenses.append({
                "description": description,
                "amount": amount,
                "category": category
            })
            print("✓ Expenses added!")
        
        elif choice == "2":
            print("\nAll Expenses:")
            for i, exp in enumerate(expenses, 1):
                print(f"{i}. {exp['description']}: ${exp['amount']:.2f} ({exp['category']})")
        
        elif choice == "3":
            total = sum(exp['amount'] for exp in expenses)
            print(f"\nTotal expenses: ${total:.2f}")

        elif choice == "4":
            category = input("Enter category: ")
            category_expenses = [exp for exp in expenses if exp['category'] == category]
            total = sum(exp['amount'] for exp in category_expenses)

            print(f"\n{category.capitalize()} expenses:")
            for exp in category_expenses:
                print(f"- {exp['description']}: ${exp['amount']:.2f}")
            print(f"Total: ${total:.2f}")

        elif choice == "5":
            break
Project_13_expense_tracker()