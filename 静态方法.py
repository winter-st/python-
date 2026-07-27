# 静态方法就是使用@staticmethod装饰器修饰的方法，它是一种可以脱离类存在的方法
# 我们为了方便维护和调用函数，常常会把一些跟类的属性没有关系的方法写在类中
# 静态方法既不能使用类属性又不能使用实例属性，实例和类都可以直接调用静态方法
# 是一种不依赖实例也不依赖类本身状态的方法
# 本质上就是一个放在类命名空间里的普通函数
# 不能直接访问类变量，没有self不能访问实例变量，不需要self/cls参数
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

    @staticmethod
    def eat(location):
        print(f"在{location}吃")
person = Person('小明', '男', 23, 170, 60)
person.eat('家里')
Person.eat('家里')