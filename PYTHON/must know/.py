# x = y = z = "Orange"
# print(x)
# print(y)
# print(z)
# fruits = ["apple", "banana", "cherry"]
# x, y, z = fruits
# print(x)
# print(y)
# print(z)
h = "awesome"

def myfunc():
  h = "fantastic"
  print("Python is " + h)
myfunc()
print("Python is " + h)

x = "fantast"
def myfunc():
  global x
  x = "fantast"
 

myfunc()

print("Python is " + x)