#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import streamlit as st
from db import get_connection
from datetime import datetime
from src.TaskManager import TaskManager
from src.Task import Task
from src.Timer import Timer
import src.authenticate_User as auth


st.set_page_config(page_title="Task Manager", layout="centered")

st.title("📝 Task Manager (Streamlit UI)")

def main():
    st.title("Ultra Task Management System")

if __name__ == "__main__":
    main()


#Loging TBD

#Task Manager Instance TBD

#Load Tasks from MySQL TBD

#Delete Task TBD

#Main UI TBD


#Save new task TBD (Not ironed out yet)
def save_task(title, desc, assigner):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tasks (title, description, assigner, timeOnTask, dateCreated) 
        VALUES (%s, %s, %s, %s, %s)
    """, (title, desc, assigner, "00:00:00", datetime.now()))
    conn.commit()
    conn.close()


#Create New Task (need to test it but structure is there)
#-----------------------------------------------------------------------------

st.subheader("Create New Task")

new_title = st.text_input("Task title")
new_desc = st.text_area("Task description")

if st.button("Add Task"):
    if new_title.strip() == "":
        st.error("Title cannot be empty.")
    else:
        save_task(new_title, new_desc, st.session_state.username)
        st.success("Task created!")
        st.experimental_rerun()