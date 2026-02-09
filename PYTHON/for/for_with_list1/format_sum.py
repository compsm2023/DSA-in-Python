a=[]
print("please enter the number")
for v in range(5):
    number=int(input("enter numer a {}".format(v)))
    a.append (number)
sum=0
for v in a:
    sum = sum + v
print ("data in a is ", a)
print("the number of all elements of amit is ",sum)