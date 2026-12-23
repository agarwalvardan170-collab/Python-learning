# try:
#   a = int(input("Please enter thhe first number"))
#   b = int(input("please enter the second number"))
#   print(f"{a} divided by {b} is {a//b}")
#   arr=[12,3,4,5]
#   for i in range(0,len(arr)):
#     print(arr[i],end =" ")
# except ZeroDivisionError as e:
#   print("Please do not divide by the zero")
# except ValueError as e:
#   print("Please do not input wrong type of item")
# except IndexError as e:
#   print("please enter the correct range")
# print("kaisa hai bhai !!!")

# def f1():
#   try:
#     f2()
#     print("you are in f1")
#   except ZeroDivisionError as e:
#     print("hello aa gye mere pass")
# def f2():
#   f3()
#   print("you inside f2")
# def f3():
#   print(F"{10//0}")
#   print("hell ji")
# f1()

bank_accounts = [
    {
        "account_id": 1001,
        "account_holder_name": "Aarav Sharma",
        "balance": 50000,
        "email": "aarav@gmail.com"
    },
    {
        "account_id": 1002,
        "account_holder_name": "Priya Verma",
        "balance": 75000,
        "email": "priya@gmail.com"
    },
    {
        "account_id": 1003,
        "account_holder_name": "Rahul Singh",
        "balance": 32000,
        "email": "rahul@gmail.com"
    },
    {
        "account_id": 1004,
        "account_holder_name": "Sneha Gupta",
        "balance": 95000,
        "email": "sneha@gmail.com"
    },
    {
        "account_id": 1005,
        "account_holder_name": "Amit Kumar",
        "balance": 120000,
        "email": "amit@gmail.com"
    },
    {
        "account_id": 1006,
        "account_holder_name": "Neha Mishra",
        "balance": 45000,
        "email": "neha@gmail.com"
    },
    {
        "account_id": 1007,
        "account_holder_name": "Vikram Yadav",
        "balance": 68000,
        "email": "vikram@gmail.com"
    },
    {
        "account_id": 1008,
        "account_holder_name": "Pooja Agarwal",
        "balance": 85000,
        "email": "pooja@gmail.com"
    },
    {
        "account_id": 1009,
        "account_holder_name": "Rohit Jain",
        "balance": 60000,
        "email": "rohit@gmail.com"
    },
    {
        "account_id": 1010,
        "account_holder_name": "Kavita Joshi",
        "balance": 110000,
        "email": "kavita@gmail.com"
    }
]
#Exceptions
class InvalidAccountIdException(Exception):
    pass
class InsufficientBalanceException(Exception):
    pass
class InvalidAmountException(Exception):
    pass
#Business Methods
def get_account_details(account_id):
    for account in accounts:
        if account["account_id"] == account_id:
            return account
    raise InvalidAccountIdException("account with the given id does not exists")
def deposit(account_id,amount):
    if amount < 0:
        raise InvalidAmountException("amount cannot be negative")
    account=get_account_details(account_id)
    account["balance"]=account["balance"]+amount
    print("Amount deposited successfully")

def withdraw(account_id,amount):
    if amount < 0:
        raise InvalidAmountException("amount cannot be negative")
    account = get_account_details(account_id)
    if amount > account["balance"]:
        raise InsufficientBalanceException("amount exceeds balance")
    account["balance"] = account["balance"] - amount
    print("Amount withdrawn successfully")

#caller code

  
  
# class InvalidAccountException(Exception):
  
# class InsufficientBalance(Exception):
  
# def get_account(account_id):
#   for account in bank_accounts:
#     if account["account_id"] == account_id:
#       return account
#   raise InvalidAccountException("User not found")

# def deposite(account_id,amount):
  
#   account = get_account(account_id)
#   account["balance"] = account["balance"]+amount
#   return f"{amount} Add your balance now your bank balancee is this {account["balance"]}"


# def Withrawl(account_id,amount):
#   account = get_account(account_id)
#   account["balance"] = account["balance"] - amount
#   return f"{amount} Substract your balance now your bank balancee is this {account["balance"]}"

# print(get_account(10000000000))
# print(deposite(1009,234))
# print(Withrawl(1009,234))
  
