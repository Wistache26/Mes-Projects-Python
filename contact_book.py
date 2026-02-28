def Project_14_contack_book():
    """Manage contacts"""
    contacts = {}

    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact")
        print("2. Search contact")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. View all contact")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            contacts[name] = {"phone": phone, "email": email}
            print("✓ contact added!")

        elif choice == "2":
            name = input("Enter name to search: ")
            if name in contacts:
                print(f"\nName: {name}")
                print(f"Phone: {contacts[name]['phone']}")
                print(f"Email: {contacts[name][email]}")

            else:
                print("Contact not food!")

        elif choice == "3":
             name = input("Enter name to update: ")
             if name in contacts:
                 phone = input("New phone (press Enter to skip): ")
                 email = input("Nem email (press Enter to skip): ")
                 if phone:
                     contacts[name]['phone'] = phone
                 if email:
                     contacts[name]['email'] = email
                 print("✓ Contact updated!")
             else:
                 print("Contact not food!")

        elif choice == "4":
            name = input("Enter name to delete: ")
            if name in contacts:
                del contacts[name]
                print("✓ Contact deleted!")
            else:
                print("Contact not found!")

        elif choice == "5":
            print("\nAll Contacts:")
            for name, info in contacts.items():
                print(f"{name}: {info['phone']}, {info['email']}")

        elif choice == "6":
            break
Project_14_contack_book()
            