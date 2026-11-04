def todo_list():
    tasks = []

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as done")
        print("4. Remove a task")
        print("5. Back to Main Menu")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter the task: ").strip()
            if title == "":
                print("Task cannot be empty.")
            else:
                tasks.append({"title": title, "done": False})
                print("Task added.")

        elif choice == "2":
            if not tasks:
                print("No tasks yet.")
            else:
                print("\nYour tasks:")
                for i, task in enumerate(tasks, start=1):
                    status = "Done" if task["done"] else "Pending"
                    print(f"{i}. [{status}] {task['title']}")

        elif choice == "3":
            if not tasks:
                print("No tasks to mark.")
                continue
            try:
                number = int(input("Enter the task number to mark as done: "))
                if 1 <= number <= len(tasks):
                    tasks[number - 1]["done"] = True
                    print("Task marked as done.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "4":
            if not tasks:
                print("No tasks to remove.")
                continue
            try:
                number = int(input("Enter the task number to remove: "))
                if 1 <= number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    print("Removed:", removed["title"])
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "5":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")
