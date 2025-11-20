#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 10:12:00 2025

@author: Oscar
"""

from datetime import datetime


class User:
    def __init__(self, display_name: str, email: str, password: str):
        self.display_name = display_name
        self.email = email
        self.password = password
        self.date_created = datetime.now()
        self.active = True

    def update_name(self, new_name: str):
        self.display_name = new_name

    def update_password(self, new_pass: str):
        self.password = new_pass


class AccountManager:

    user_list = []

    ##########################################################################
    def create_account(self):
        print("create_account has been called\n")

        display_name = input("Enter display name: \n")
        email = input("Enter email address: \n")
        password = input("Enter password: \n")

        new_user = User(display_name, email, password)
        self.user_list.append(new_user)

        print("\nAccount created successfully!\n")
        return

    ##########################################################################
    def delete_account(self):
        print("delete_account has been called\n")
        email = input("Enter the email of the account to delete: \n")

        i = 0
        while i < len(self.user_list):
            if email == self.user_list[i].email:
                self.user_list.pop(i)
                print("Account successfully deleted.\n")
                break
            i += 1

        if i == len(self.user_list):
            print("Account not found.\n")

        return

    ##########################################################################
    def edit_account(self):
        print("edit_account has been called\n")
        email = input("Enter the email of the account you want to edit: \n")

        i = 0
        while i < len(self.user_list):
            if email == self.user_list[i].email:
                print("Account found!\n")
                break
            i += 1

        if i == len(self.user_list):
            print("Account not found.\n")
            return

        print("Enter 1 to edit display name, 2 to edit email, or 3 to edit password:\n")
        choice = input().strip()

        if choice == "1":
            new_name = input("Enter new display name: \n")
            self.user_list[i].update_name(new_name)
        elif choice == "2":
            new_email = input("Enter new email: \n")
            self.user_list[i].email = new_email
        elif choice == "3":
            new_pass = input("Enter new password: \n")
            self.user_list[i].update_password(new_pass)
        else:
            print("Invalid selection.\n")

        print("Account updated successfully!\n")
        return

    ##########################################################################
    def display_accounts(self):
        print("display_accounts has been called\n")

        if len(self.user_list) == 0:
            print("No accounts found.\n")
            return

        for user in self.user_list:
            print(f"Display Name: {user.display_name}")
            print(f"Email: {user.email}")
            print(f"Date Created: {user.date_created}")
            print(f"Active: {'Yes' if user.active else 'No'}")
            print("\n")

        return

    ##########################################################################
    def deactivate_account(self):
        print("deactivate_account has been called\n")
        email = input("Enter the email of the account to deactivate: \n")

        for user in self.user_list:
            if email == user.email:
                user.active = False
                print("Account successfully deactivated.\n")
                return

        print("Account not found.\n")
        return


##############################################################################
# Test program
##############################################################################

if __name__ == "__main__":
    amanager = AccountManager()

    while True:
        print("Enter 1 to display accounts, 2 to create a new one, 3 to edit an existing one,")
        print("4 to delete an account, 5 to deactivate an account, or 6 to exit.\n")

        selection = input("Enter your choice: ").strip()

        if selection == "1":
            amanager.display_accounts()
        elif selection == "2":
            amanager.create_account()
        elif selection == "3":
            amanager.edit_account()
        elif selection == "4":
            amanager.delete_account()
        elif selection == "5":
            amanager.deactivate_account()
        elif selection == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid response.\n")
