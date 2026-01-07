tasks = []

def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)

def update_task():
    view_tasks()
    try:
        num = int(input("Enter task number to update: "))
        if 1 <= num <= len(tasks):
            tasks[num-1] = input("Enter new task: ")
            print("Task updated!")
        else:
            print("Invalid number!")
    except:
        print("Enter valid number.")

def delete_task():
    view_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num-1)
            print("Task deleted!")
        else:
            print("Invalid number!")
    except:
        print("Enter valid number.")
