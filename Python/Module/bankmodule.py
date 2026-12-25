balance = 1000

def check_balance():
    return balance

def deposit(amount):
    global balance
    if amount > 0:
        balance += amount
        return "Amount deposited successfully"
    return "Invalid amount"

def withdraw(amount):
    global balance
    if amount <= 0:
        return "Invalid amount"
    elif amount > balance:
        return "Insufficient balance"
    else:
        balance -= amount
        return "Amount withdrawn successfully"
