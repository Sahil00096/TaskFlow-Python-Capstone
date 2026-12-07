from productivity import analyze_productivity

from task_manager import (
    initialize_storage,
    add_task,
    view_tasks,
    update_task,
    delete_task,
    search_tasks,
)


def main():

    initialize_storage()

    while True:

        
        print("\n" + "=" * 40)
        print("          WELCOME TO TASKFLOW")
        print("=" * 40)

        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Productivity Analysis")
        print("7. Exit")

        print("=" * 40)

        choice = input("Enter your choice (1-7): ").strip()


        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            search_tasks()

        elif choice == "6":
            analyze_productivity()
        elif choice == "7":
            print("Thank you for using TaskFlow!")
            break    

        else:
            print("Invalid choice! Please select 1-7.")


if __name__ == "__main__":
    main()

