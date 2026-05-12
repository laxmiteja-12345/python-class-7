a=5
if(type(a) is int):
    print("True")
else:
    print("False")

a=5.5
if(type(a) is not float):
    print("False")
else:
    print("True")

x = 20
y= 20
if(x is y):
    print("x and y SAME identity")
else:
    print("x any y are different identity")

c=7.9
print(type(c) is not float)