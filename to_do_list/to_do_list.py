def main():
    tasks = []

    while True:
        print("\n -----To Do list-----")
        print("Add your Task")
        print("Show task")
        print("Mark as done")
        print("exit")

        choice = input("enter your choice: ")
        if choice == '1':
            print()
            n_tasks = int(input("How many task do you want to add?"))

            for i in range(n_tasks):
                task = input("Enter a task: ")
                tasks.append({"task": task, "done": False})
                print("task added")

        elif choice == '2':
            print("\n tasks:")
            for index, task in enumerate(tasks):
                status = "Done" if task["done"] else "not done"
                print(f"{index + 1}. {task['task']} - {status}")

        elif choice == '3':
            task_index = int(input("enter the task number to mark done: ")) - 1
            if 0<=task_index<len(tasks):
                tasks[task_index]["done"] = True
                print("Task marked as done!")
            else:
                print("invalid task number")
        elif choice == '4':
            print("Exiting To-Do List.")
            break

        else:
            print("Invalid choice. Please try again")

if __name__ == '__main__':
    main()


