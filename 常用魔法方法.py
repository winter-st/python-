'''
魔法方法：
    以双下划线开头或结尾的特殊方法，用于定义对象的底层行为
    不需要人工调用，会在特定时间执行

'''
#__init__创建完之后调用，给对象绑定属性
#__new__实际的构造方法，实例化对象的时候
#1 __str__: 在对象被打印的时候自动触发，可以定义对象被打印的时候输出的信息
class People:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        '''
        需要返回字符串
        :return:
        '''
        return f'我叫{self.name},今年{self.age}岁'
obj=People('xiaohua',19)
print(obj)


#2.__call__在对象调用时会自动触发该方法 是对象可以像函数一样被调用
class Foo:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __call__(self, *args, **kwargs):
        return f'{self}被调用'
obj=Foo('xiaoming',20)
print(obj())
