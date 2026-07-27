#1.封装一个类
class Person:
    '''人类'''
    #定义属性
    # 类属性只能在类中定义
    name=None
    sex=None
    age=None
    height=None
    weight=None
    food='米饭'
    #定义行为
    def eat(self,location):
        print(f'{person1.name}正在{location}吃{self.food}')
        '''eat'''
    def drink(self,location):
        print(f'{person2.name}正在{location}喝水')
        '''drink'''
    def sleep(self):
        '''sleep'''
    def walk(self):
        '''walk'''

# 现在得到了一个Person类，但这个类没有具体数据
# 2.类的实例化
# Person=Person()
# Person.name='shuyyy'
# Person.age='19'
# Person.sex='male'
# Person.height='173'
# Person.weight='100'
# print(f'姓名:{Person.name}\n性别:{Person.sex}\n
    # 年龄:{Person.age}\n身高:{Person.height}\n体重:{Person.weight}')


#3.初始化方法__init__
#第一个参数为self的函数为实例函数，相关(self.)为实例属性

    def __init__(self,name,age,sex,height,weight):
        #实例属性
        self.name=name
        self.sex=sex
        self.age=age
        self.height=height
        self.weight=weight
person1=Person('shuyyy',19,'male',173,100)
print(f'姓名:{person1.name}\n性别:{person1.sex}\n年龄:{person1.age}\n'
      f'身高:{person1.height}\n体重:{person1.weight}')
person1.eat('家里')
#实例直接调用
Person.eat(person1,'家里')
#类使用实例方法
person2=Person('winter',25,'female',164,100)
person2.drink('公司')



