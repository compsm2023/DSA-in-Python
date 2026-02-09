balance = 0
transaction_list = [0] * 10
countor = 0

def deposite(amount):
    global balance
    if amount > 0:
        balance += amount
        record_transaction(amount)

def withdraw(amount):
    global balance
    if amount > 0 and balance >= amount:
        balance -= amount
        record_transaction(-amount)

def record_transaction(amount):
    global countor
    if countor == 10:
        countor = 0
    transaction_list[countor] = amount
    countor += 1

def statement():
    print("Balance =", balance)
    print("Last Transactions:")
    for i in range(10):
        if transaction_list[i] != 0:
            print("|Transaction {}| ---> |{}|".format(i + 1, transaction_list[i]))
    print("...............---------...............")

print("Welcome to the interactive piggy bank")
print("Help")
print("Type 'd' to deposit")
print("Type 'w' to withdraw")
print("Type 's' to print the statement")
print("Type 'q' to quit")
print("Type 'h' for help")

key = input("Enter the key for your task > ").lower()

while key != "q":
    if key == "s":
        statement()
    elif key == "d":
        amount = int(input("Please enter the value to be deposited: "))
        if amount >= 0:
            deposite(amount)
            statement()
        else:
            print("Please enter a valid amount.")
    elif key == "w":
        amount = int(input("Please enter the value to withdraw: "))
        if amount > balance:
            print("You don't have enough balance.")
            print("Available balance:", balance)
        elif amount >= 0:
            withdraw(amount)
            statement()
        else:
            print("Please enter a valid amount.")
    elif key == "h":
        print("Help:")
        print("Type 'd' to deposit")
        print("Type 'w' to withdraw")
        print("Type 's' to print the statement")
        print("Type 'h' for help")
        print("Type 'q' to quit")
    else:
        print("Enter the correct key.")

    key = input("Enter the key for your task > ").lower()

print("Thank you for using Piggy Bank!")
