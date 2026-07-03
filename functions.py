# List to store tasks
tasks = []


def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    print("Task added successfully!")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["done"] else "Not Done"
            print(f"{i}. {task['task']} - {status}")


def mark_done():
    if len(tasks) == 0:
        print("No tasks to mark.")
        return

    view_tasks()

    try:
        number = int(input("Enter task number to mark as done: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print("Task marked as done!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    if len(tasks) == 0:
        print("No tasks to delete.")
        return

    view_tasks()

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")
