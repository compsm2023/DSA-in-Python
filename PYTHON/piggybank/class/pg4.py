class Piggybank():
    def __init__(self):
        print("entering init")
        print("the id is",id(self))
        print("leaving of self")
pg1=Piggybank() # this is the instent  creation 
print(id(pg1))
pg1.balance=10
pg1.lt=10
print(pg1.balance)
print(pg1.lt)

# __init__ is the constructor 
