#ATM Console code by Kutslay19

import random

Attempts = 3
Max_Deposit = 1000
Min_Deposit = 50
Max_Withdrawal = 2000
Min_Withdrawal = 50
Balance = 2031

#Pin wall
while Attempts > 0:
    Pin = input('Please enter your pin code: ')
    if len(Pin) == 4 and Pin.isdigit(): # Pin has to be a 4-digit number 
        print('Pin Successful')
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
            if Min_Deposit < amount < Max_Deposit:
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
            print(f'Your current balance is R{Balance}')
        else:
            print('Returning to Menu')

    elif Option == '2':
        withdraw = Withdrawal()
        if withdraw is not None:
            if withdraw <= Balance:
                Balance = Balance - withdraw
                print(f'Your current balance is R{Balance}')
            else:
                print('Insufficient Funds')
        else:
            print('Returning to Menu')

    elif Option == '3':
        print(f'Your current balance is {Balance}')

    elif Option == '4':
        print('Good Bye!!')
        break
    else:
        print('Please choose either option 1, 2, 3, or 4!')
