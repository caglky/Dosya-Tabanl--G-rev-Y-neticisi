class TaskManager:
    def __init__(self, filename = "tasks.txt"):
        self.filename = filename
        self.tasks = []

    def load_tasks(self):
        with open(self.filename, "r") as file:
            for line in file:
                line = line.strip()
                index, tasks, status = line.split("-")
                if status == "True":
                    status = "Done"
                else:
                    status = "Not Yet"
                self.tasks.append([tasks, status])
        return self.tasks

    def list_task(self):
        print("---TASK LIST---")
        for i, (task,status) in enumerate (self.tasks, start=1):
            print(f"{i} : {task} => {status}")

    def add_task(self):
        self.list_task()
        newTask = input("Enter new task: ").strip()
        self.tasks.append([newTask, "Not Yet"])
        print("Succesfully, added")
    
    def delete_task(self):
        self.list_task()
        taskNo = int(input("Which task number you wanna delete: ")) #in list we put both task and status, so to delete with index is best solution for this example
        if 1 <= taskNo <= len(self.tasks):
            self.tasks.pop(taskNo-1)
            print("Succesfully deleted")
        else:
            print("Please choose from list!!!")
    
    def save_task (self):
        not_yet_tasks = []
        done_task = []
        for task, status in self.tasks:
            if status == "Done" :
                done_task.append([task, status])
            else:
                not_yet_tasks.append([task, status])
        sortedTasks = not_yet_tasks + done_task
        with open(self.filename, "w") as file:
            for i , taskInfo in enumerate(sortedTasks, start=1):
                task, status = taskInfo
                file.write(f"{i}-{task}-{status}\n")
        self.task = sortedTasks
        print("Tasks saved succesfully.")
    
    def change_status(self):
        self.list_task()
        taskNo = int(input("Which task number you wanna change status: "))
        if 1<= taskNo <= len(self.tasks):
            curStatus = self.tasks[taskNo-1][1]
            if curStatus == "Done":
                curStatus == "Not Yet"
            else:
                curStatus == "Done"
            print("Succesfully changed")
        else:
            print("Please choose from list!!!!")

def main():
    manager = TaskManager(filename="tasks.txt")
    manager.load_tasks()

    while True:
        print("\n---MANAGE YOUR TASK---\n")
        print("1. List my tasks: ")
        print("2. Add new task: ")
        print("3. Delete task: ")
        print("4. Save my tasks: ")
        print("5. Change status of my task: ")
        print("6. Exit: ")
    
        choice = input("Choose an option: ").strip()
        if choice == "1":
            manager.list_task()
        elif choice == "2":
            manager.add_task()
        elif choice == "3":
            manager.delete_task()
        elif choice == "4":
            manager.save_task()
        elif choice == "5":
            manager.change_status()
        elif choice == "6":
            print (f"You finished the program")
            break
        else:
            print("Please make valid choice!!!")
if __name__ == "__main__":
    main()
