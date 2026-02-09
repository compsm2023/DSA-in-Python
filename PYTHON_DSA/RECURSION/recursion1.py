# 1}write the recursive function to print first N natural numbers.
def f(n):
    if n > 0:
            f(n-1)
            print(n,end=' ')
            
f(10)
print("\n")
# 2}write the recursive function to print first N natural numbers in reverse order.
def reverse(n):
      if n > 0:
            print(n,end=' ')
            reverse(n-1)
reverse(10)

print("\n")
# 3}write the recursive function to print first N odd numbers.
def odd(n):
    if n > 0:
            odd(n-1)
            print(2*n-1,end=' ')          
odd(10)
print("\n")

# 4}write the recursive function to print first N even numbers.
def even(n):
    if n > 0:
            even(n-1)
            print(2*n,end=' ')        
even(10)
print("\n")

# 5}write the recursive function to print first N odd numbers in reverse order.
def oddR(n):
    if n > 0:
            print(2*n-1,end=' ')     
            oddR(n-1)     
oddR(10)
print("\n")

# 4}write the recursive function to print first N even numbers in reverse order.
def evenR(n):
    if n > 0:
            print(2*n,end=' ')        
            evenR(n-1)
evenR(10)
print("\n")