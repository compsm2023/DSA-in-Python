# write a recursive function to calculate sum of the first N natural numbers.
def sumN(n):
    if n==0:
        return 0
    return n + sumN(n-1)
print(sumN(10))


# write a recursive function to calculate sum of the first N odd natural numbers.
def oddN(n):
    if n==0:
        return 0
    return 2*n-1 + oddN(n-1)
print(oddN(9))


# write a recursive function to calculate sum of the first N even natural numbers.
def evenN(n):
    if n==0:
        return 0
    return 2*n + evenN(n-1)
print(evenN(11))


# write a recursive function to calculate factorial of a number.
def facto(n):
    if n==0:
        return 1
    return n*facto(n-1)
print(facto(4))
# write a recursive function to calculate sum of squares of first N naturnal number
def sumSquareN(n):
    if n==0:
        return 0
    return ((n*n) + (sumSquareN(n-1)))
print(sumSquareN(5))
print("\n")