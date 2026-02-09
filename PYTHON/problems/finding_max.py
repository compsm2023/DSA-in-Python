# Without using max(), find the largest number in a list.
# l=[1,2,4,3,5]
# if l[0]>=l[1] and l[0]>=l[2] and l[0]>=l[3] and l[0]>=l[4]:
#     print("the largest number is",l[0])
# elif l[1]>=l[0] and l[1]>=l[2] and l[1]>=l[3] and l[1]>=l[4]:
#     print("the largest number is",l[1])
# elif l[2]>=l[1] and l[2]>=l[0] and l[2]>=l[3] and l[2]>=l[4]:
#     print("the largest number is",l[2])
# elif l[3]>=l[2] and l[3]>=l[1] and l[3]>=l[0] and l[3]>=l[4]:
#     print("the largest number is",l[3])
# elif l[4]>=l[0] and l[4]>=l[2] and l[4]>=l[3] and l[4]>=l[1]:
#     print("the largest number is",l[4])

l=[1,2,3,4,5]
largest=l[0]
for num in l:
    if num>largest:
        largest=num
print("the largest number is :",largest)