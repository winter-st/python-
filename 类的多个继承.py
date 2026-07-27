'''#继承多个类的基础语法
class Baseclass1():#基类1
    def planA(self):
        pass
class Baseclass2():#基类2
    def planB(self):
        pass
class mydriveclass(Baseclass1,Baseclass2):
    def new_(self):
        pass
    def planA(self):
        print("这是从Baseclass1继承的方法")
    def planB(self):
        print("这是从Baseclass1继承的方法")
'''

'''会飞又会游泳的鸭子'''
class flymixin():
    def fly(self):
        print('Flying')
class swimmixin():
    def swim(self):
        print('Swimming')
class Duck(flymixin,swimmixin):
    def quack(self):
        print('Quack!')
d=Duck()
d.fly(),d.swim(),d.quack()


'''
同名方法冲突示范 显示解决
两个父类都有greet 子类决定两个都调用
'''
class A:
    def greet(self):
        print('hello,A!')

class B:
    def greet(self):
        print('hello,B!')

class C(A,B):
    def greet(self):
        A.greet(self)
        B.greet(self)
C().greet()

'''
mro方法解析顺序
'''
class a():
    def func(self):
        print('调用了a的func')
class b(a):
    def func(self):
        print('调用了b的func')
class c(a):
    def func(self):
        print('调用了c的func')
class d(b,c):
    pass
e=d()
e.func()
if __name__=='__main__':
    print(a.__mro__)#a-->object
    print(b.__mro__)#b-->a-->object
    print(c.__mro__)
    print(d.__mro__)



