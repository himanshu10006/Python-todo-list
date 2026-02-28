import os

FILE_NAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return file.readlines()

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        file.writelines(tasks)

# Add task
def add_task(task):
    tasks = load_tasks()
    tasks.append("[ ] " + task + "\n")
    save_tasks(tasks)
    print("Task added successfully!")

# View tasks
def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n Your Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task.strip()}")

# Delete task
def delete_task(task_number):
    tasks = load_tasks()
    if 0 < task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        save_tasks(tasks)
        print(f" Deleted: {removed.strip()}")
    else:
        print("Invalid task number!")

# Mark task as completed
def complete_task(task_number):
    tasks = load_tasks()
    if 0 < task_number <= len(tasks):
        tasks[task_number - 1] = tasks[task_number - 1].replace("[ ]", "[✔]")
        save_tasks(tasks)
        print("🎉 Task marked as completed!")
    else:
        print("Invalid task number!")

# Main Menu
def main():
    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Complete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            task = input("Enter new task: ")
            add_task(task)
        elif choice == "3":
            view_tasks()
            num = int(input("Enter task number to delete: "))
            delete_task(num)
        elif choice == "4":
            view_tasks()
            num = int(input("Enter task number to complete: "))
            complete_task(num)
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()