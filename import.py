import time

tasks = []

def add_task(task):
    tasks.append(task)
    print("Task added")

def show_tasks():
    if not tasks:
        print("No tasks")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

while True:
    print("\n1 - Add task")
    print("2 - Show tasks")
    print("3 - Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task(input("Task name: "))
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        print("Exiting...")
        time.sleep(1)
        break
    else:
        print("Invalid choice")
