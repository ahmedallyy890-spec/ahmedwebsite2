class Task:
    def __init__(self, task_name, task_id, date, finish):
        self.task_name = task_name
        self.task_id = task_id
        self.date = date
        self.finish = finish


tasks = []


def add():
    input_name = input("Enter the task name: ")
    input_id = input("Enter the task id: ")
    input_date = input("Enter the task date: ")
    new_task = Task(input_name, input_id, input_date, "❌")
    tasks.append(new_task)
    print("Task Added Succussfly! ✅\n")


def display():
    if not tasks:
        print("No tasks yet ❌.\n")
    else:
        for i in tasks:
            print(f"Task Name: {i.task_name}")
            print(f"Task ID: {i.task_id}")
            print(f"Task Date: {i.date}")
            print(f"Finish: {i.finish}")
            print("\n" + "-" * 50 + "\n")



def mark_as_done():
    if not tasks:
        print("No tasks yet ❌.\n")
    else:
        input_id = input("Enter the input id to mark it: ")
        for i in tasks:
            if input_id == i.task_id:
                i.finish = "✅"
                print("Task Marked Succussfly! ✅\n")
                break
        else:
            print("Task not found ❌.\n")


def display_finished_tasks():
    if not tasks:
        print("No tasks yet ❌.\n")
    else:
        for i in tasks:
            if i.finish == "✅":
                print(f"Task Name: {i.task_name}")
                print(f"Task ID: {i.task_id}")
                print(f"Task Date: {i.date}")
                print(f"Finish: {i.finish}")
                print("\n" + "-" * 50 + "\n")


def edit():
    if not tasks:
        print("No tasks yet ❌.\n")
    else:
        input_id = input("Enter the task id to edit it: ")
        for i in tasks:
            if input_id == i.task_id:
                print("1. Edit Name")
                print("2. Edit ID")
                print("3. Edit Date")
                print("4. Remove mark")
                print("5. Cancel")
                choice2 = input("Enter your choice: ")
                if choice2 == "1":
                    new = input("Enter the new task name: ")
                    i.task_name = new
                    print("Task Edited Succussfly! ✅\n")
                    break

                elif choice2 == "2":
                    new = input("Enter the new task ID: ")
                    i.task_id = new
                    print("Task Edited Succussfly! ✅\n")
                    break

                elif choice2 == "3":
                    new = input("Enter the new task date: ")
                    i.date = new
                    print("Task Edited Succussfly! ✅\n")
                    break

                elif choice2 == "4":
                    i.finish = "❌"
                    print("Task Edited Succussfly! ✅\n")
                    break

                elif choice2 == "5":
                    print("")
                    break

                else:
                    print("Invalid choice ❌.\n")
                    break
        else:
            print("Task not found ❌.\n")


def remove_task():
    if not tasks:
        print("No tasks yet ❌.\n")
    else:
        input_id = input("Enter the input id to mark it: ")
        for i in tasks:
            if input_id == i.task_id:
                tasks.remove(i)
                print("Task Removed Succussfly! ✅\n")
                break
        else:
            print("Task not found ❌.\n")


print("\t\t\t Welcome to  the | TO DO LIST APP 📝 | \n" + "-"*86)

while True:

    print("1. Add task")
    print("2. Edit task")
    print("3. Display tasks")
    print("4. Mark as done")
    print("5. Display finished tasks only")
    print("6. Remove task")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("")
        add()

    elif choice == "2":
        print("")
        edit()

    elif choice == "3":
        print("")
        display()

    elif choice == "4":
        print("")
        mark_as_done()

    elif choice == "5":
        print("")
        display_finished_tasks()

    elif choice == "6":
        print("")
        remove_task()

    elif choice == "7":
        break

    else:
        print("Invalid choice ❌.\n")