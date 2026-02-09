def f1(a,b=9):
    print("a is ",a)
    print("b is",b)
    r=2*a+3*b
    return r
print("program execution starts ")
r1=f1(b=2,a=3)
r2=f1(3)
r3=f1(12,43)
print("r1=",r1,"r2=",r2,"r3",r3)
r4=f1(f1(2,5),f1(33,54))
print("r4=",r4)

print("program is completed ")