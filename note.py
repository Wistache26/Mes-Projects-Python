def Project_15_note_app():
    """Take and save notes to a file"""
    while True:
        print("\n=== Note App ===")
        print("1. Create new note")
        print("2. View notes")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            note = input("Enter your note: ")
            with open("notes.txt", "a") as file:
                file.write(note + "\n")
            print("✓ Note saved!")

        elif choice == "2":
            try:
                with open("notes.txt", "r") as file:
                    notes = file.readlines()
                    print("\nYour Notes:")
                    for i, note in enumerate(notes, 1):
                        print(f"{i}. {note.strip()}")
            except FileNotFoundError:
                print("No notes found!")

        elif choice == "3":
            break
Project_15_note_app()