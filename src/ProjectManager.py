from Project import Project
from datetime import date


class ProjectManager:

    project_list = []

        
##############################################################################

    def create_project(self):

        new_project = Project()

        answer = input("Enter project name below: \n")
        new_project.project_name = answer

        answer = input("Would you like to add a description? Enter Y for yes: \n")

        if answer == "Y":
            answer = input("Enter description below: \n")
            new_project.project_description = answer

        new_project.user = "Placeholder Name"
        new_project.project_status = "Not Completed"
        new_project.date_created = date.today()
        
        print("\n")
        self.project_list.append(new_project)
        return

#############################################################################


    def delete_project(self):
        
        name = input("Enter the name of the project you want to delete below: \n")

        i = 0
        while(i < len(self.project_list)):
            if name == self.project_list[i].project_name:
                self.project_list.pop(i)
                print("Project successfully deleted\n")
                break
            i += 1

        if i == len(self.project_list):
            print("Project name not found\n")
        
        return

#############################################################################

    def edit_project(self):

        answer = input("Enter the name of the project you want to edit below: \n")

        i = 0
        while(i < len(self.project_list)):
            if answer == self.project_list[i].project_name:
                print("Project successfully found!\n")
                break
            i += 1

        if i == len(self.project_list):
            print("Project name not found\n")
            return


        selection = input("Enter 1 to edit name, 2 edit description, 3 to edit user, or 4 to edit status: \n")


        if selection == "1":
            answer = input("Enter new name below: \n")
            self.project_list[i].project_name = answer

        elif selection == "2":
            answer = input("Enter a new description: \n")
            self.project_list[i].project_description = answer
            
        elif selection == "3":
            answer = input("Enter a username: \n")
            self.project_list[i].user = answer

        elif selection == "4":
            answer = input("Enter project status: \n")
            self.project_list[i].project_status = answer

        else:
            print("Invalid response\n")

        print("\n")
        return


############################################################################

    def display_projects(self):

        print("\n")

        i = 0
        while(i < len(self.project_list)):
            print("Project Name: " + self.project_list[i].project_name + "\n")

            if self.project_list[i].project_description != None:
                print("Project Description: " + self.project_list[i].project_description + "\n")

            print("Assigned User: " + self.project_list[i].user + "\n")
            print("Project Status: " + self.project_list[i].project_status + "\n")
            print(f"Date Created: {self.project_list[i].date_created}\n")
            
            print("\n")
            i += 1
        
        return


#############################################################################


    def open_project(self):
        
        name = input("Enter the name of the project you want to open below: \n")

        i = 0
        while(i < len(self.project_list)):
            if name == self.project_list[i].project_name:
                print("Project successfully found!\n")
                break
            i += 1


        if i == len(self.project_list):
            print("Project name not found\n")
            return

        self.project_list[i].start_tasks()
        

        return

    
#############################################################################

    def displayByName(self):

        return
