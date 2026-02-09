from functools import reduce
num = [ 1,2,3,4]
sum_of_squares = reduce(lambda acc,x:acc+x**2,num)  # acc = is the accumulator
print(sum_of_squares)                               #   x is the current number
# the reduce is applied from left to right

                     

# 🔍 What does reduce() do?
# The reduce() function reduces a list to a single value by applying 
# a function cumulatively to the elements.
# reduce(function, iterable)

# 🔁 Step-by-step:
# First Call:
# acc = 1 (first item), x = 2
# => 1 + 2² = 1 + 4 = 5

# Second Call:
# acc = 5, x = 3
# => 5 + 3² = 5 + 9 = 14

# Third Call:
# acc = 14, x = 4
# => 14 + 4² = 14 + 16 = 30