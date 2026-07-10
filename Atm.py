#ATM Console code by Kutslay19

import random
import json


class ATM:
    def __init__(self):
        self.pin = str(random.randint(0, 9999)).zfill(4) 
        self.balance = random.randint(50, 10000) #Each person or account would get a random current balance

def save_accounts(accounts):
    data = {account.pin: account.balance for account in accounts}
    with open('accounts.json', 'w') as f:
        json.dump(data, f)


def save_accounts_dict(data):
    with open('accounts', 'w') as f:
        json.dump(data, f)

def load_accounts():
    try:
        with open('accounts.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return{}
    
accounts_data = load_accounts()
accounts = [ATM() for _ in range(3)]
save_accounts(accounts)
accounts_data = load_accounts()
print('New accounts created, Test pins applicable')
for pin in accounts_data:
    print(pin)

if not accounts_data:
    accounts = [ATM() for _ in range(3)]
    save_accounts(accounts)
    accounts_data = load_accounts()
    print('New accounts created, Test pins applicable')
    for pin in accounts_data:
        print(pin)


Attempts = 3
Max_Deposit = 1000
Min_Deposit = 50
Max_Withdrawal = 2000
Min_Withdrawal = 50

#Pin wall
while Attempts > 0:
    pin = input('Please enter your pin code: ')
    if pin in accounts_data: #Checking if the pin is in accounts data
        print('Pin Successful')
        Balance = accounts_data[pin] #Produces a random amount set to different pins
        break
    else:
        Attempts = Attempts - 1
        print(f'Pin incorrect, you have {Attempts} attempt left!')
    
if Attempts == 0:
    print('Too many incorrect attempts made, please contact your local bank.')
    exit()


#Deposit Function
def Deposit():
    while True:
        amount = input('How much would you like to deposit? (Enter 0 if you wish to return) \nR ')
        if amount == '0':
            return None
        if amount.isdigit():
            amount = int(amount)
            if Min_Deposit <= amount <= Max_Deposit:
                return amount
            elif amount < Min_Deposit:
                print(f'Minumum Deposit is R{Min_Deposit}')
            else:
                print(f'Maximum Deposit is {Max_Deposit}')
            
        else:
            print("Please enter an amount.")
        

#Withdrawal Function
def Withdrawal():
    while True:
        amount = input('How much would u like to Withdraw? (Enter 0 if you wish to return) \nR ')
        if amount == "0":
            return None
        if amount.isdigit():
            amount = int(amount)
            if Min_Withdrawal <= amount <= Max_Withdrawal:
                return amount
            elif amount < Min_Withdrawal:
                print(f"Minimum withdrawal is R{Min_Withdrawal}")
            else:
                print(f"Maximum Withdrawal is R{Max_Withdrawal}")
        else:
            print("Enter an amount")


#ATM MAIN MENU
while True:
    Option = input('What would like to do? (choose from 1-4)\n1.Deposit\n2.Withdraw\n3.Check Balance\n4.Exit\n')
    if Option == '1':
        deposit = Deposit()
        if deposit is not None:
            Balance = Balance + deposit
            accounts_data[pin] = Balance
            save_accounts_dict(accounts_data)
            print(f'Your current balance is R{Balance}')
        else:
            print('Returning to Menu')

    elif Option == '2':
        withdraw = Withdrawal()
        if withdraw is not None:
            if withdraw <= Balance:
                Balance = Balance - withdraw
                accounts_data[pin] = Balance
                save_accounts_dict(accounts_data)
                print(f'Your current balance is R{Balance}')
            else:
                print('Insufficient Funds')
        else:
            print('Returning to Menu')

    elif Option == '3':
        print(f'Your current balance is R{Balance}')

    elif Option == '4':
        print('Good Bye!!')
        break
    else:
        print('Please choose either option 1, 2, 3, or 4!')
