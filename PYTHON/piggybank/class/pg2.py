import sys
class PiggyBank:
    pass
# creating the first object
pg1=PiggyBank()
print(pg1)
print(hex(id(pg1)))
print(sys.getsizeof(pg1))
print(type(pg1))
print(pg1.__class__)                                                                                                                                                             
# creating the second object
pg2=PiggyBank()
print(pg2)
print(hex(id(pg2)))
print(sys.getsizeof(pg2))
