# def f1(*args,a, b):
#     print("a is",a)
#     print("b is",b)
#     print("args is ", args)
# f1(1,2,3,4,5)
# f1(10,20,30,40,50)
# print("ends")
# ///////////////////////////////////////////////
# def f1(a, b,*args):
#     print("a is",a)
#     print("b is",b)
#     print("args is ", args)
# f1(1,2,3,4,5)
# f1(10,20,30,40,50)
# print("ends")
# /////////////////////////////////
# def f1(a, b=3,*args):
#     print("a is",a)
#     print("b is",b)
#     print("args is ", args)
# f1(1)
# f1(10,20,30,40,50)
# print("ends")
# //////////////////////////////////
def f1(a, b=3,*vicky):
    print("a is",a)
    print("b is",b)
    print("args is ", vicky)
f1(1)
f1(10,20,30,40,50)
print("ends")