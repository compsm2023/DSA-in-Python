balance=0
lt=0
def deposite(amount):
    global balance
    global lt
    if(amount>0):
        balance=balance+amount
        lt=amount
        
def withdraw(amount):
    global balance
    global lt
    if(balance >= amount):
        balance=balance - amount
        lt=-amount

def statement():
    print("balance=", balance)
    print("last transaction",lt)


print("welcome to the piggy bank")
print("there are some keys that helps you for accessing the piggybank")
print("Type 'd' to deposite ")
print("Type 'w' to withdraw ")
print("Type 's' to statement ")
print("Type 'h' to access help ")
print("Type 'q' to quit\n")


key=input("enter the key which task you want to do.Key>").lower()
while key!="q":
    if(key == "s"):
        statement()
    elif(key == "d"):
        amount=int(input("please enter the value to be deposited"))
        if amount>=0:
            deposite(amount)
            statement()
        elif amount<0:
            print("please enter the correct amount")
    elif(key == "w"):
            amount=int(input("please enter the value to be withdraw"))
            if amount > balance:
                print("you don't have that much amount to withdraw")
                print("you have only",balance,"rupees in your account")
            elif amount <= balance:  
                withdraw(amount)
                statement()
                
    elif (key == "h"):
        print("help") 
        print("Type 'd' to deposite ")
        print("Type 'w' to withdraw ")
        print("Type 's' to statement ")
        print("Type 'h' to access help ")
        print("Type 'q' to quit\n") 

    else :
        print("enter the corret key")
    key=input("enter the key which task you want to do.Key>").lower()
print("thank you for using piggy bank")    

