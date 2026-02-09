class PiggyBank:
    pass
pg1 = PiggyBank()
print(pg1)
print(id(pg1))
print(pg1.__class__)
pg1.balance=10
pg1.lt=1-10
print(pg1.balance)
print(pg1.lt)

print("second pg2")
pg2 = PiggyBank()
print(pg2)
print(id(pg2))
print(pg2.__class__)
pg2.balance=200
pg2.lt=1-200
print(pg2.balance)
print(pg2.lt)

print(isinstance(pg1,PiggyBank))
print(isinstance(pg2,PiggyBank))