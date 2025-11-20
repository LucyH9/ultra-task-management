from datetime import datetime

class User:
    def __init__(self, displayName, email, password):
        ##Initialize all variables for the new user
        self.displayName = displayName
        self.email = email
        self.dateCreated = datetime.now()
        self.active = True
        self.password = password
    
    def updateName(self, newName):
        self.displayName = newName
        
    def updatePassword(self, newPass):
        ##Update the stored password only if the entered password is valid
        if newPass is None or newPass == "":
            print("Your new password cannot be empty.")
            return
        self.password = newPass