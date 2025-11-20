#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from datetime import datetime
from Timer import Timer


class Task:
    
    def __init__(self, title: str, desc: str, dateCreated: datetime, 
                 assigner=None, assignee=None):
        self.title = title
        self.desc = desc
        self.assigner = assigner
        self.assignee = assignee
        self.timer = Timer()  # Each task gets its own timer instance
        self.timeOnTask = "00:00:00"
        self.dateCreated = dateCreated
        self.dateAssigned = None
        self.dateStarted = None
        self.dateFinished = None
        self.deadline = None
    
    def updateTitle(self, newTitle: str) -> None:
        self.title = newTitle
    
    def updateDesc(self, newDesc: str) -> None:
        self.desc = newDesc
    
    def timeTask(self) -> None:
        self.timeOnTask = self.timer.effort_actual()
    
    def __str__(self) -> str:
        return (f"Task: {self.title}\n"
                f"Description: {self.desc}\n"
                f"Assigner: {self.assigner}\n"
                f"Assignee: {self.assignee}\n"
                f"Time on Task: {self.timeOnTask}\n"
                f"Created: {self.dateCreated}\n"
                f"Deadline: {self.deadline}")


# Example usage and testing
if __name__ == "__main__":
    # Create a test task
    task = Task(
        title="Implement Task class",
        desc="Create Task.py with all required attributes and methods",
        dateCreated=datetime.now()
    )
    
    print("Created task:")
    print(task)
    
    # Test updating title
    print("\nUpdating title...")
    task.updateTitle("Implement Task and TaskManager classes")
    print(f"New title: {task.title}")
    
    # Test updating description
    print("\nUpdating description...")
    task.updateDesc("Create both Task.py and TaskManager.py files")
    print(f"New description: {task.desc}")
    
    # Test timer integration
    print("\nTesting timer integration...")
    import time
    task.timer.go()
    time.sleep(2)
    task.timer.stop()
    task.timeTask()
    print(f"Time on task: {task.timeOnTask}")
