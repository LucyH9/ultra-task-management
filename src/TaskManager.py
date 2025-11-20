#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from Task import Task
from datetime import datetime
from typing import Dict, List


class TaskManager:
    
    def __init__(self):
        self.taskLog: Dict[Task, List] = {}
        self.authManagers: List = []
    
    def addTask(self, user: str) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to add tasks.")
            return
        
        # Get task details from input
        title = input("Enter task title: ").strip()
        desc = input("Enter task description: ").strip()
        
        # Create new task
        new_task = Task(
            title=title,
            desc=desc,
            dateCreated=datetime.now(),
            assigner=user
        )
        
        # Add to task log with empty user list initially
        self.taskLog[new_task] = []
        print(f"Task '{title}' created successfully.")
    
    def removeTask(self, user: str) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to remove tasks.")
            return

        #Prompt for task title
        title = input("Enter the name of the task you want to remove: ")
        
        # Find and remove task
        task_to_remove = None
        for task in self.taskLog:
            if task.title == title:
                task_to_remove = task
                break
        
        if task_to_remove:
            del self.taskLog[task_to_remove]
            print(f"Task '{title}' removed successfully.")
        else:
            print(f"Task '{title}' not found.")
    
    def changeTask(self, user: str) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to change tasks.")
            return
        
        #Prompt for task title
        title = input("Enter the name of the task you want to change: ")

        # Find task
        task_to_change = None
        for task in self.taskLog:
            if task.title == title:
                task_to_change = task
                break
        
        if not task_to_change:
            print(f"Task '{title}' not found.")
            return
        
        # Show options for what to change
        print(f"\\nEditing task: {title}")
        print("1) Update title")
        print("2) Update description")
        choice = input("Select what to change: ").strip()
        
        if choice == "1":
            new_title = input("Enter new title: ").strip()
            task_to_change.updateTitle(new_title)
            print("Title updated successfully.")
        elif choice == "2":
            new_desc = input("Enter new description: ").strip()
            task_to_change.updateDesc(new_desc)
            print("Description updated successfully.")
        else:
            print("Invalid choice.")
    
    def assign(self, user) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to assign tasks.")
            return
        
        # get user to assign
        assignee = input("Enter the name of the user: ")

        # Get task title to assign
        title = input("Enter task title to assign: ").strip()
        
        # Find task
        task_to_assign = None
        for task in self.taskLog:
            if task.title == title:
                task_to_assign = task
                break
        
        if not task_to_assign:
            print(f"Task '{title}' not found.")
            return
        
        # Assign the task
        task_to_assign.assignee = assignee
        task_to_assign.dateAssigned = datetime.now()
        
        # Add assignee to task's user list if not already there
        if assignee not in self.taskLog[task_to_assign]:
            self.taskLog[task_to_assign].append(assignee)
        
        print(f"Task '{title}' assigned to {assignee}.")
    
    def addManager(self, user: str) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to add managers.")
            return

        newUser = input("Enter the name of the user you wish to add as a manager: ")

        if newUser not in self.authManagers:
            self.authManagers.append(newUser)
            print(f"{newUser} added as authorized manager.")
        else:
            print(f"{newUser} is already an authorized manager.")
    
    def removeManager(self, user: str) -> None:
        # Permission check
        if user not in self.authManagers:
            print(f"Error: {user} is not authorized to remove managers.")
            return

        exUser = input("Enter the name of the user you wish to remove as a manager: ")
        
        if exUser in self.authManagers:
            self.authManagers.remove(exUser)
            print(f"{exUser} removed from authorized managers.")
        else:
            print(f"{exUser} is not an authorized manager.")
    
    def displayTasks(self) -> None:
        if not self.taskLog:
            print("No tasks in the system.")
            return
        
        print("\n=== Task List ===")
        for task, users in self.taskLog.items():
            print(f"\nTask: {task.title}")
            print(f"Description: {task.desc}")
            print(f"Assigner: {task.assigner}")
            print(f"Assignee: {task.assignee}")
            print(f"Time on Task: {task.timeOnTask}")
            print(f"Created: {task.dateCreated}")
            print(f"Assigned Users: {', '.join(str(u) for u in users) if users else 'None'}")
            print("-" * 50)


# Example usage and testing
if __name__ == "__main__":
    # Create TaskManager instance
    tm = TaskManager()
    
    # Add initial manager
    tm.authManagers.append("admin")
    print(f"Initial manager: {tm.authManagers}")
    
    # Test adding a task
    print("\\n--- Testing addTask ---")
    tm.addTask("admin")
    
    # Test adding another manager
    print("\\n--- Testing addManager ---")
    tm.addManager("admin", "", "manager2")
    
    # Display tasks
    print("\\n--- Testing displayTasks ---")
    tm.displayTasks()
    
    # Test unauthorized access
    print("\\n--- Testing unauthorized access ---")
    tm.addTask("unauthorized_user")
