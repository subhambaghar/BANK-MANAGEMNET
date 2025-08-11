import json
import string
import random
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []
    
    def __init__(self):
        self.load_data()
    
    @classmethod
    def load_data(cls):
        try:
            if Path(cls.database).exists():
                with open(cls.database, 'r') as file:
                    cls.data = json.load(file)
            else:
                cls.data = []
        except Exception as e:
            print(f"Error reading the database: {e}")
            cls.data = []
    
    @classmethod
    def save_data(cls):
        try:
            with open(cls.database, 'w') as file:
                json.dump(cls.data, file, indent=4)
        except Exception as e:
            print(f"Error saving data to the database: {e}")
    
    def create_account(self, first_name, last_name, age, email, phone, pin):
        if not all([first_name, last_name, email, phone, pin]):
            raise ValueError("All fields are required!")
        
        if not pin.isdigit() or len(pin) != 4:
            raise ValueError("PIN must be a 4-digit number")
        
        account_number = ''.join(random.choices(string.digits, k=10))
        
        info = {
            "First Name": first_name,
            "Last Name": last_name,
            "Age": age,
            "Email": email,
            "Phone Number": phone,
            "Account Number": account_number,
            "Pin": int(pin),
            "Balance": 0.0
        }
        
        Bank.data.append(info)
        Bank.save_data()
        return info
    
    def authenticate(self, account_number, pin):
        if not account_number or not pin:
            return None
        
        user_data = [user for user in Bank.data 
                    if user['Account Number'] == account_number 
                    and str(user['Pin']) == pin]
        
        return user_data[0] if user_data else None
    
    def deposit(self, user, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        user['Balance'] += amount
        Bank.save_data()
        return user['Balance']
    
    def withdraw(self, user, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if amount > user['Balance']:
            raise ValueError("Insufficient funds")
        
        user['Balance'] -= amount
        Bank.save_data()
        return user['Balance']
    
    def update_details(self, user, new_data):
        for key in ['First Name', 'Last Name', 'Age', 'Email', 'Phone Number']:
            if new_data.get(key):
                user[key] = new_data[key]
        
        if new_data.get('Pin'):
            if not str(new_data['Pin']).isdigit() or len(str(new_data['Pin'])) != 4:
                raise ValueError("PIN must be a 4-digit number")
            user['Pin'] = int(new_data['Pin'])
        
        Bank.save_data()
        return user
    
    def delete_account(self, user):
        Bank.data.remove(user)
        Bank.save_data()
        return True