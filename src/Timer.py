#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 09:12:15 2025

@author: Jake
"""

from datetime import datetime

class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None

    def set_start_time(self):
        self.start_time = datetime.now()

    def set_end_time(self):
        self.end_time = datetime.now()

    def go(self):
        self.set_start_time()

    def stop(self):
        self.set_end_time()

    def effort_actual(self):
        if not self.start_time or not self.end_time:
            return "Timer has not been started and stopped properly."

        duration = self.end_time - self.start_time
        total_seconds = int(duration.total_seconds())

        # Format the numbers to fit an easily readable time in 00:00:00
        hours = total_seconds // 3600 
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


# # Example usage:
# if __name__ == "__main__":
#     import time
#     timer = Timer()
#     timer.go()
#     time.sleep(3)
#     timer.stop()
#     print(timer.effort_actual())  # Example output: 00:00:03