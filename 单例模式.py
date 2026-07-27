'''
单例模式：
    基于某种方法让类实例化得到的对象都是同一个
    在python中，单例模式是一种设计模式，用于确保一个类仅创建一个实例，
    并提供一个全局访问点来访问
'''
#1.天然单例模式
#简单高效
#实例化逻辑固定，无法延迟初始化
from singleton_module import instance
print(instance)


#2.类方式实现实例化
class Mysql:
    __instance=None

    def __init__(self,ip,port):
        self.ip=ip
        self.port=port

    @classmethod
    def from_conf(cls):#这里的cls就是Mysql
        if cls.__instance is None:
            cls.__instance=cls("127.0.0.1",3306)
        return cls.__instance

obj=Mysql.from_conf()
obj2=Mysql.from_conf()
obj3=Mysql.from_conf()
obj4=Mysql.from_conf()
obj5=Mysql("127.0.0.1",3306)
print(id(obj))
print(id(obj2))
print(id(obj3))
print(id(obj4))
print(id(obj5))
#第二次调用__instance的值发生改变了程序return了



#3.装饰器
#只初始化一次
def single_dec(cls):
    _insances={}#存储实例{类：实例}
    def wrapper(*args,**kwargs):
        if cls not in _insances:
            _insances[cls]=cls(*args,**kwargs)
        return _insances[cls]
    return wrapper

@single_dec
class Myclass:
    def __init__(self,value):
        self.value=value


a=Myclass('实例一')
b=Myclass('实例二')
print(a is b)
print(a,b)
print(a.value,b.value)








