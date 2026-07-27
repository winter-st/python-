'''
类的公有属性和方法就是我们想给别人使用的属性和方法，也被称作对外的接口
类的私有属性和方法就是我们不想给别人使用的属性和方法，不能在类外直接调用
私有属性/私有方法
   一种是通过隐藏属性名实现的私有，一种是通过修改属性名实现的私有

'''
'''私有属性'''
#1.隐藏属性名
# 可以在属性名前面加一个下划线来对外隐藏属性名，
# 类属性和实例属性都是通过加下划线来隐藏自己的。
# 隐藏的属性在类内部可以随便使用，在类外也可以被强行使用。
class Person:
    _name = None  # 加下划线对外隐藏类属性name
    sex = None
    age = None
    height = None
    weight = None
    food = '大米饭'
    def __init__(self,name,age,sex,height,weight):
        self._name=name
        self.sex=sex
        self.age=age
        self.height=height
        self.weight=weight
Person._name = '小明'
print(Person._name)  # 小明
person = Person('小明', '男', 23, 170, 60)
#强行使用
person._name='shuyyy'
print(person._name)
#2.修改属性名
# 可以在属性名前面加两个下划线来修改属性名，类属性和实例属性都是通过加下划线来修改自己的
# 修改的属性在类内部可以随便使用，在类外也可以被强行使用
class Person:
    __name = None  # 加两个下划线把类属性name改为_Person__name
    sex = None
    age = None
    height = None
    weight = None
    food = '大米饭'
    def __init__(self, name, sex, age, height, weight):
        self.__name = name
        self.sex = sex
        self.age = age
        self.height = height
        self.weight = weight
person2 = Person('小明', '男', 23, 170, 60)
# print(Person.__name)报错 type object 'Person' has no attribute '__name'
# 认为没有属性__name
#通过_Person_name访问类属性name
print(Person._Person__name )#None
print(person2._Person__name)#小明


