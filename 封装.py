'''
封装：
    面向对象编程的核心之一
    将属性和函数捆绑为一个整体，通过访问权限限制外部对内部的直接访问
    通过信息隐藏接口暴露，实现数据的保护，代码的解耦和模块化开发，使得程序更健壮
'''
class BankAcount:
    _a=10#单下划线不强制私有隐藏变量
    __c=11#双下划线 私有属性（强制隐藏）
    def __init__(self,password):
        self.__balance=0
        self.__password=password#对内不隐藏

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount

    def withdraw(self,amount,pwd):
        if pwd==self.__password and amount<=self.__balance:
            self.__balance-=amount
            return True
        return False

    def balance(self):
        return self.__balance

    def __tetst(self):
        print('11111')

    def set_info(self,pwd):
        if type(pwd) is not  str:
            print('密码必须是字符串')
            return
        self.__password=pwd


#正常
acount=BankAcount("123456")
acount.deposit(1000)
print(acount.balance())
#不正常
#这种情况根本没有更改到真正的余额，只是个对象新增了属性
acount.__balance=10000000
print(acount.balance())
print(acount.__balance)
#从命名空间可以看出
print(acount.__dict__)

acount._BankAcount__balance=2000
print(acount.balance())
print(BankAcount.__dict__)
'''
封装
    1.严格控制查看属性
    2.可以通过对外开放的方法间接访问到属性
    3.严格控制属性的修改
    4.指定校验逻辑
'''