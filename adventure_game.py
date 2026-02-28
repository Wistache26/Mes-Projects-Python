def project_23_adventure_game():
    """Simple text adventure game"""
    inventory = []

    def room1():
        print("\nYou are in a dark room. There's a door to the NORTH and EAST.")
        choice = input("Which way? ").lower()

        if choice == "north":
            room2()
        elif choice == "east":
            room3()
        else:
            print("Invalid choice!")
            room1()

    def room2():
        print("\nYou find a KEY on the floor!")
        if "key" not in inventory:
            inventory.append("key")
            print("You took the key.")
        print("There's a door to the SOUTH.")

        choice = input("Which way?").lower()
        if choice == "south":
            room1()

    def room3():
        print("\nYou se a locked CHEST and a door to the WEST.")
        if "key" in inventory:
            choice = input("OPen chest or go WEST? ").lower()
            if choice == "open" or choice == "chest":
                print("\n🎉 You opened the chest and found TREASURE! You win!")
                return
        else:
            print("The chest is locked. Ypu need a key.")
            choice == input("Go WEST? ").lower()

        if choice == "west":
            room1()

    print("=== Adventure Game ===")
    print("Find the treasure to win!")
    room1()
project_23_adventure_game()
