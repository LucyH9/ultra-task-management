from TaskManager import TaskManager


class Project:

    def __init__(self):
        self.project_name = ""
        self.project_description = None
        self.user = ""
        self.project_status = ""
        self.date_created = None
        self.tmanager = TaskManager()
        self.tmanager.authManagers.append("Placeholder Name")


    def start_tasks(self):

        while True:
            print("\nProject Name: "+self.project_name+"\n")

            print("1) to add task")
            print("2) to remove task")
            print("3) to assign task")
            print("4) to display tasks")
            print("5) to edit task")
            print("6) to add manager")
            print("7) to remove manager")
            select = input("8) to exit project\n")

            if select == "1":
                self.tmanager.addTask(self.user)
            elif select == "2":
                self.tmanager.removeTask(self.user)
            elif select == "3":
                self.tmanager.assign(self.user)
            elif select == "4":
                self.tmanager.displayTasks()
            elif select == "5":
                self.tmanager.changeTask(self.user)
            elif select == "6":
                self.tmanager.addManager(self.user)
            elif select == "7":
                self.tmanager.removeManager(self.user)
            elif select == "8":
                break
            else:
                print("Invalid Input.\n")
