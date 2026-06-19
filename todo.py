print("=== TO DO LIST APP ===")

tasks = []

while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task Added!")

    elif choice == "2":
        print("\nYour Tasks:")

        for task in tasks:
            print("-", task)

    elif choice == "3":

        print("\nYour Tasks:")

        for i, task in enumerate(tasks):
            print(i + 1, "-", task)

        delete_task = int(input("Enter task number to delete: "))

        if 1 <= delete_task <= len(tasks):
            tasks.pop(delete_task - 1)
            print("Task Deleted!")
        else:
            print("Invalid Task Number")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")