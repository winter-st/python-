global_var = "Hello"
def modify_string():
    global global_var
    global_var += ", World!"
    return global_var
print(modify_string())
'''global 是 Python 中的一个关键字，用于区分变量引用是否来自全局作用域。
它允许函数内部访问和修改外部定义的变量，并将其视为全局变量而不是新创建的局部变量'''
def outer1():
    x=5
    def inner1():
        nonlocal x
        x+=1
        print(x)
    inner1()
outer1()
def func():
    b=100
    def func2():
        print('=======')
        nonlocal b
        b+=1
        print(b)
    func2()
func()
def outer():
    y = 10.5
    def inner():
        nonlocal y
        print(y*2)
    inner()
outer()
'''nonlocal计数器'''
def aaa1():
    count=0
    def counter():
        nonlocal count
        count+=1
        print(f'Count is now {count}')
    return counter
aaa=aaa1()
aaa()
aaa()
aaa()