# write the program to read 5 numbers from keyboard and print there sum and avg using while loop 

i=0
sum=0
while i<5:
    print("enter number")
    num = int(input())
  
    sum=sum+num
    i+=1
print("sum is", sum)
print("Avg is",sum/5)
 