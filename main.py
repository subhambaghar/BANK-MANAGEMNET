import json
import string
import random
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database, 'r') as file:
                data = json.load(file)
        else:
            print("Database file does not exist.")
    except Exception as e:
        print(f"Error reading the database: {e}")
    # Save the data to the database
    @staticmethod
    def __savedata(data):
        try:
            with open(Bank.database, 'w') as file:
                file.write(json.dumps(Bank.data))
        except Exception as e:
            print(f"Error saving data to the databse: {e}")
    def createaccount(self):
        info = {
            "First Name": input("Enter your first name: "),
            "Last Name": input("Enter your last name: "),
            "Age": int(input("Enter your age: ")),
            "Email": input("Enter your email: "),
            "Phone Number": input("Enter your phone number: "),
            "Account Number": ''.join(random.choices(string.digits, k=10)),
            "Pin": int(input("Enter a 4-digit pin: ")),             
            "Balance": 0
        } 
        if len(str(info['Pin'])) != 4:
            print("Pin must be a 4-digit number.")
        else:
            print("Account created successfully!")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please remember your account number and pin for future reference.")

            Bank.data.append(info)
            Bank.__savedata(Bank.data)  
    def depositmoney(self):
        account_number = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [user for user in Bank.data if user['Account Number'] == account_number and str(user['Pin']) == pin]

        if userdata == False:
            print("Invalid account number or pin.")
        else:
            amount = float(input("Enter the amount to deposit: "))
            if amount <= 0:
                print("Deposit amount must be positive.")
            else:
                userdata[0]['Balance'] += amount
                Bank.__savedata(Bank.data)
                print(f"Successfully deposited {amount}. New Balance: {userdata[0]['Balance']}") 
    def withdrawmoney(self):
        account_number = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [user for user in Bank.data if user['Account Number'] == account_number and str(user['Pin']) == pin]

        if userdata == False:
            print("Invalid account number or pin.")
        else:
            amount = float(input("Enter the amount to withdraw: "))
            if amount > userdata[0]['Balance']:
                print("Insufficient balance.")
            else:
                userdata[0]['Balance'] -= amount
                Bank.__savedata(Bank.data)
                print(f"Sucessfully withdrew {amount}. New Balance: {userdata[0]['Balance']}")
    def showdetails(self):
        account_number = input("Enter your account number: ")
        pin = input("Enter your pin: ")
        userdata = [user for user in Bank.data if user['Account Number'] == account_number and str(user['Pin']) == pin]

        print("Account dtails: ")
        if userdata == False:
            print("Invalid account number or pin.")
        else:
            for key, value in userdata[0].items():
                print(f"{key} : {value}")
    def updatedetails(self):
        acccount_number = input("Enter your account number: ")
        pin = input("Entr your pin: ")
        userdata = [user for user in Bank.data if user['Account Number'] == acccount_number and str(user['Pin']) == pin]

        if userdata == False:
            print("Invalid account number or pin.")
        else:
            print("Entr your new details: ")

            newdata = {
                "First Name": input("Enter your first name: "),
                "Last Name": input("Enter your last name: "),
                "Email": input("Enter your updated email: "),
                "Phone Number": input("Enter your phone number: "),
                "Pin": int(input("Enter a 4-digit pin: "))             
            }
            if newdata['First Name'] == '':
                newdata['First Name'] = userdata[0]['First Name']
            if newdata['Last Name'] == '':
                newdata['Last Name'] = userdata[0]['Last Name']
            if newdata['Email'] == '':
                newdata['Email'] = userdata[0]['Email']
            if newdata['Phone Number'] == '':
                newdata['Phone Number'] = userdata[0]['Phone Number']
            if not (1000 <= newdata['Pin'] <= 9999):
                print("Pin must be a 4-digit number.")
          
            newdata['Account Number'] = userdata[0]['Account Number']
            newdata['Balance'] = userdata[0]['Balance']
            newdata['Age'] = userdata[0]['Age']

            for user in newdata:
                if newdata[user] == userdata[0][user]:
                    continue
                else:
                    userdata[0][user] = newdata[user]
            Bank.__savedata(Bank.data)
            print("Details updated successfully!")
    def deleteaccount(self):
        account_number = input("Enter your account number: ")
        pin = input("Enter your pin: ")

        userdata = [user for user in Bank.data if user['Account Number'] == account_number and str(user['Pin']) == pin]

        if userdata == False:
            print("Invalid account number or pin.")
        else:
            choose = input("Are you sure you want to delete your account? (yes/no): ")
            if choose == 'yes' or choose == 'Yes':
                print("Account deleted successfully!")
                Bank.data.remove(userdata[0])
                Bank.__savedata(Bank.data)
            else:
                print("Account deletion cancelled.")
                return
user = Bank()

print("Press 1 to create a new account")
print("Press 2 to deposit money into your account")
print("Press 3 to withdraw money from your account")
print("Press 4 to chek details")
print("Press 5 to update your details")
print("press 6 to delete your account")
print("Press 7 to exit")

choice = int(input("Enter your choice: "))

if choice == 1:
    user.createaccount()
elif choice == 2:
    user.depositmoney()
elif choice == 3:
    user.withdrawmoney()
elif choice == 4:
    user.showdetails()
elif choice == 5:
    user.updatedetails()
elif choice == 6:
    user.deleteaccount()
elif choice == 7:
    print("Exiting the apllication. Goodbye!")
else:
    print("Invalid choice. Please try again.")
    exit()