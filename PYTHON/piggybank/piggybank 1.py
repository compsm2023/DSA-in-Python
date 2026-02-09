def deposite(amount):
    global balance
    balance =0
    global lt
    balance=balance + amount
    lt=amount
    print("balance=", balance)
    lt =0 
    print("last transaction=",balance)



deposite(1298)