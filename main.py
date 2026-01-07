from menu import show_menu
from tasks import add_task, view_tasks, update_task, delete_task

while True:
    show_menu()
    choice = input("Choose (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Bye 👋")
        break
    else:
        print("Invalid choice!")
