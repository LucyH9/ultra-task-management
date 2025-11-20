#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 09:14:42 2025

@author: Jake
"""

from Timer import Timer  # assuming the Timer class is in a file named Timer.py

def main():
    timer = Timer()
    
    # Start the timer using input
    print("Press 1 to start")
    try:
        command = input().strip()
        if command == "1":
            timer.go()
            print("\nTimer started")
        else:   # Catch situations where improper values are input
            print("Invalid command") 
            return
    except Exception:   # Catch program breaking exceptions
        print("Invalid command")
        return
    
    # Stop the timer
    print("\nPress 2 to stop")
    try:
        command = input().strip()
        if command == "2":
            timer.stop()
            print("\nTimer stopped")
        else:   # Catch situations where improper values are input
            print("Invalid command")
            return
    except Exception:   # Catch program breaking exceptions
        print("Invalid command")
        return

    # Display the recorded time on task
    print("\nTime on task:")
    print(timer.effort_actual())
    print("\nHave a nice day!")


if __name__ == "__main__":
    main()