# Write a function that returns the sum of all even numbers in a list.
l=[]
for i in range(5):
    l.append(int(input("enter the numbers")))
print(l)

def Even():
    j=0
    sum_even=0
    while j<5:
        if l[j] % 2==0:
            print("even number found",l[j])
            sum_even+=l[j]
        j+=1
    print("sum of even number:", sum_even)
Even()
     

   
        
        
        
    
    
    