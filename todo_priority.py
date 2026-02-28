def project_19_todo_priority():
    """To-Do list whith priority levels"""
    tasks = []

    while True:
        print("\n=== Priority To-Do List )===")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark complete")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Task description: ")
            priority = input("Priority (high/medium/low): ")
            tasks.append({
                "task": task,
                "priority": priority,
                "completed": False
            })
            print("✓ Task added!")

        elif choice == "2":
            # Sort by priority
            priority_order = {"high": 1, "medium": 2, "low": 3}
            sorted_tasks = sorted(tasks, key=lambda x: priority_order.get(x['priority'], 4))

            print("\nYour Tasks:")
            for i, task in enumerate(sorted_tasks, 1):
                status = "✓" if task['completed'] else "o"
                print(f"{i}. [{status}] {task['task']} - Priority: {task['prority'].upper()}")

        elif choice == "3":
            task_num = int(input("Enter task number to mark complete: "))
            if 1 <= task_num <= len(tasks):
                tasks[task_num - 1]['completed'] = True
                print("✓ Task marked as complete!")

        elif choice == "4":
            task_num = int(input("Enter task number to delete: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"✓ Deleted: {removed['task']}")

        elif choice == "5":
            break
project_19_todo_priority()