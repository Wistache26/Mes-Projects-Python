def Project_8_shopping_list():
    """Manage a shopping list"""
    shopping_list = []

    while True:
        print("\n=== Shopping List ===")
        print("1. Add item")
        print("2. Remove item")
        print("3. View List")
        print("4. Exit")

        choice = input("Choose an option: ")
        
        if choice == "1":
            item = input("Enter item to add: ")
            shopping_list.append(item)
            print(f"✓ Added: {item}")

        elif choice == "2":
            item = input("Enter item to remove: ")
            if item in shopping_list:
                shopping_list.remove(item)
                print(f"✓ removed: {item}")
            else:
                print("Item not found!")

        elif choice == "3":
            print("\nYour Shopping List:")
            if shopping_list:
                for i, item in enumerate(shopping_list, 1):
                    print(f"{i}. {item}")
            else:
                print("List is empty!")

        elif choice == "4":
            print("Goodbye!")
            break
Project_8_shopping_list()


