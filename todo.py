TASKS_FILE = "texts.text"


def load_tasks():
    """Load tasks from a file"""
    try:
        with open(TASKS_FILE, "r") as f:
            return [ line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return[]
    
def save_tasks(tasks):
    with open(TASKS_FILE,"w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("\n No tasks Yet")

    else:
        print("\n Your TO-DO list:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}.{task}")  

def add_task(tasks):
    task = input("Enter a new task : ").strip()
    if task:
        tasks.append(task)
        print(f" added: {task}")
    else:
        print("Task cannot be empty")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        num = int(input("Enter task num to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Deleted : {removed}")           
        else:
            print("Invalid number.")
    except ValueError:
        print("please enter a valid num.")

def main():
    tasks = load_tasks()
    while True:
            print("\n ==== TO-DO LIST MENU ====")
            print("1 . View tasks")
            print("2 . Add task")
            print("3 . Delete task")
            print("4 . Save and exit")

            choice = input("Choose an option (1-4): ").strip()

            if choice == "1":
                show_tasks(tasks)
            elif choice == "2":
                add_task(tasks) 
            elif choice == "3":
                delete_task(tasks)
            elif choice == "4":
                save_tasks(tasks)
                print("Tasks saved. goodbye.")
                break
            else:
                print("invalid choice try again")

if __name__ == "__main__":
    main()