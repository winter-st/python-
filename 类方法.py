# 类方法就是用@classmethod装饰器修饰的方法
# 使用类作为第一个参数
# 类方法只能使用类属性不可用于实例属性
# 实例和类都可以直接调用类方法

class Person:
    name = None
    sex = None
    age = None
    height = None
    weight = None
    food = '大米饭'
    #类属性

    def __init__(self, name, sex, age, height, weight):
        self.name = name
        self.sex = sex
        self.age = age
        self.height = height
        self.weight = weight
        #实例属性

    @classmethod
    def eat(cls, location):  # 使用@classmethod修饰后，就成了类方法，第一个参数cls接收类
        """
        吃东西
        :param location: 位置
        :return:
        """
        print(f'{cls.name}正在{location}吃{cls.food}')  # 只能使用类属性


person = Person('小明', '男', 23, 170, 60)
person.eat('家里')  # 实例调用类方法
Person.eat('家里')  # 类调用类方法 {person.height}\n体重: {person.weight}')