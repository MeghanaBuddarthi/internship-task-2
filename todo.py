#!/usr/bin/env python3

TASK_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from file"""
    tasks = []
    try:
        with open(TASK_FILE, "r") as f:
            for line in f:
                tasks.append(line.strip())   # remove newline characters
    except FileNotFoundError:
        pass  # if file doesn't exist, return empty list
    return tasks


def save_tasks(tasks):
    """Save tasks to file"""
    with open(TASK_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")


def view_tasks(tasks):
    """Display tasks"""
    if not tasks:
        print("\nNo tasks added yet.\n")
        return
    print("\nYour To-Do List:")
    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")
    print()


def add_task(tasks):
    """Add a new task"""
    task = input("Enter task to add: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added!\n")
    else:
        print("Task cannot be empty.\n")


def remove_task(tasks):
    """Remove a task by number"""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Removed: {removed}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    tasks = load_tasks()

    while True:
        print("""
---- To-Do List App ----
1) View tasks
2) Add task
3) Remove task
4) Exit
""")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option, try again.\n")


if __name__ == "__main__":
    main()
