#@author: Lucy Herrera Salcedo
from ProjectManager import ProjectManager
from Timer import Timer
import authenticate_User as auth

def login():
    """
    Attempt a login using authenticate_User.autheticate_user(username, password).
    Returns True if login successful, False otherwise.
    """
    print("=== Login ===")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    try:
        #Define autheticate_user
        ok = auth.autheticate_user(username, password)
    except AttributeError:
        print("Debug test: authenticate_user problem with it or calling it here. Check that.")
        return False
    return ok

def timer_menu(timer: Timer):
    while True:
        print("\n--- Timer Menu ---")
        print("1) Start timer")
        print("2) Stop timer")
        print("3) Show elapsed (if stopped)")
        print("4) Return to main menu")
        choice = input("> ").strip()
        if choice == "1":
            timer.go()
            print("Timer started.")
        elif choice == "2":
            timer.stop()
            print("Timer stopped.")
        elif choice == "3":
            print("Elapsed:", timer.effort_actual())
        elif choice == "4":
            return
        else:
            print("Invalid selection.")

def projects_menu(pmanager: ProjectManager):
    while True:
        print("\n--- Projects Menu ---")
        print("1) Display projects")
        print("2) Create new project")
        print("3) Edit existing project")
        print("4) Delete a project")
        print("5) Open a project")
        print("6) Return to main menu")
        choice = input("> ").strip()
        if choice == "1":
            pmanager.display_projects()
        elif choice == "2":
            pmanager.create_project()
        elif choice == "3":
            pmanager.edit_project()
        elif choice == "4":
            pmanager.delete_project()
        elif choice == "5":
            pmanager.open_project()
        elif choice == "6":
            return
        else:
            print("Invalid selection.")

def main_ui():
    print("Welcome to the Simple Task Manager (Rudimentary UI for checkin for Software Construction Class)\n")
    print("-------------------------------------------------------------------------------------------------")
    pmanager = ProjectManager()
    timer = Timer()

    #Login first option
    print("Do you want to login?")
    choice = input("Enter Y to login, type anything else will continue as guest: ").strip().upper()
    #We currently dont have a created user for our UI so anything else that will be entered will continue as guest
    #Create new users TBD
    logged_in = False
    if choice == "Y":
        logged_in = login()
        if not logged_in:
            print("Login failed. Continuing as guest.\n")
    else:
        print("Continuing as guest.\n")

    while True:
        print("\n=== Main Menu ===")
        print("---------------------------------------------------------------------------------------------")
        print("1) Projects")
        print("2) Timer")
        print("3) Exit")
        selection = input("> ").strip()

        if selection == "1":
            projects_menu(pmanager)
        elif selection == "2":
            timer_menu(timer)
        elif selection == "3":
            print("Thank you for using our program :D!")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main_ui()
