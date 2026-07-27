'''私有方法'''
#隐藏方法名
class Person:
    __name = None  # 加两个下划线把类属性name改为_Person__name
    sex = None
    age = None
    height = None
    weight = None
    food = '大米饭'
    def __init__(self, name, sex, age, height, weight):
        self.__name = name  # 加两个下划线把实例属性name改为_Person__name
        self.sex = sex
        self.age = age
        self.height = height
        self.weight = weight

    @classmethod
    def _eat(cls, location):  # 使用下划线对外隐藏类方法
        print(f'{cls.__name}正在{location}吃{cls.food}')
Person._eat("家里")#None正在家里吃大米饭


class Person:
    food = '大米饭'

    def __init__(self, name, sex, age, height, weight):
        self.__name = name  # 加两个下划线把实例属性name改为_Person__name
        self.sex = sex
        self.age = age
        self.height = height
        self.weight = weight

    def _eat(self, location):  # 使用下划线对外隐藏实例方法
        print(f'{self.__name}正在{location}吃{self.food}')
person3=Person('shuyyy','男',19,173,54)
person3._eat('家里')

#修改方法名
class Person:
    __name = None  # 加两个下划线把类属性name改为_Person__name
    sex = None
    age = None
    height = None
    weight = None
    food = '大米饭'

    def __init__(self, name, sex, age, height, weight):
        self.__name = name  # 加两个下划线把实例属性name改为_Person__name
        self.sex = sex
        self.age = age
        self.height = height

    def __init__(self, name, sex, age, height, weight):
        self.__name = name  # 加两个下划线把实例属性name改为_Person__name
        self.sex = sex

    @classmethod
    def __eat(cls, location):  # 使用下划线对外隐藏类方法使用两个下划线把类方法eat改为_Person__eat
        print(f'{cls.__name}正在{location}吃{cls.food}')
# Person.__eat("家里")type object 'Person' has no attribute '__eat'
Person._Person__eat("家里")
person4 = Person('小明', '男', 23, 170, 60)
person4._Person__eat('家里')