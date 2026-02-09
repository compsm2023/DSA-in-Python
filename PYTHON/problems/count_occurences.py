# Count how many times a given number appears in a list.
a=[1,1,2,33,4]
b=int(input("enter that  number if you want to check that number how many times appers in the list "))
c=0
for i in a:
    if b==i:
        c=c+1
        
if c>0:
    print("the number ",b,"is appears",c,"times")   
else:
    print("the number is not present in the list ")
    