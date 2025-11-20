# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 12:33:07 2025

@author: Braulio
"""
import csv
import hashlib

#don't know what the actual name of the dataset with the users will be called
USERS_FILE = "users.csv"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def autheticate_user(username, password):
    hashed_input = hash_password(password)
    try:
        with open(USERS_FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 2 and row[0] == username and row[1] == hashed_input:
                    print("Login was successful")
                    return True
    except FileNotFoundError:
        print("No user registered with that Username")
    print("Invalid username or password.")
    return False     
