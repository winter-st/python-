def add1(a,b):
    return a+b
def add2(a,b):
    return [a,b,a+b]
def add3(a,b):
    return str(a+b)
def add4(a,b):
    return True
print(add1(1,2),type(add1(1,2)))
print(add2(1,2),type(add2(1,2)))
print(add3(1,2),type(add3(1,2)))
print(add4(1,2),type(add4(1,2)))
