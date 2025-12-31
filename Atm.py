#ATM Console code by Kutslay19

PIN = "0101"
Attempts = 3
Balance = 1000
Max_Deposit = 1000
Min_Deposit = 50
Max_Withdrawal = 2000
Min_Withdrawal = 50

while Attempts > 0:
    pin = input("Please enter you pin: ")
    if pin == PIN:
        print("Pin successful")
        break
    else:
        Attempts = Attempts - 1
        print(f"Pin Incorrect. You have {Attempts} attempts left")
if Attempts == 0:
    print("Too many attempts. CARD BLOCKED!")
    exit()


def Deposit():
    while True:
        amount = input("How much would u like to deposit? (Enter 0 if you wish to return) R ")
        if amount == "0":
            return None
        if amount.isdigit():
            amount = int(amount)
            if Min_Deposit <= amount <= Max_Deposit:
                return amount
            elif amount < Min_Deposit:
                print(f"Minimum deposit is R{Min_Deposit}")
            else:
                print(f"Maximum deposit is R{Max_Deposit}")
        else:
            print("Enter an amount")
        if amount == 0:
            return None


def Withdrawal():
    while True:
        amount = input("How much would u like to Withdraw? (Enter 0 if you wish to return) R ")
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


while True:
    Option = input("Would you like to\n1.Deposit\n2.Withdraw\n3.Check Balance\n4.Exit?\n5.(choose 1, 2, 3 or 4): ")
    if Option == "1":
        deposit = Deposit()
        if deposit is not None:
            Balance = Balance + deposit
            print(f"Your Current balance is R{Balance}")
        else:
            print("Returning to Menu")
    elif Option == "2":
        withdraw = Withdrawal()
        if withdraw is not None:
            if withdraw <= Balance:
                Balance = Balance - withdraw
                print(f"Your Current balance is R{Balance}")
            else:
                print("Insufficient funds")
        else:
            print("Returning to Menu")
    elif Option == "3":
        print(f"Your available balance is R{Balance}")
    elif Option == "4":
        print("Goodbye")
        break
    else:
        print("Please choose either 1, 2, 3 or 4")






