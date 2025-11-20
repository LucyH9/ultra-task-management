import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       #Change this when needed
        password="Team10UISubgroup",       #Password for my current SQL
        database="taskmanager"
    )