#继承一个类
# Student继承与Person Student会得到Person里的所以属性和方法
class Person():
    '''人类'''
    food='大米饭'
    def __init__(self,name,sex,age):
        self._name=name
        self.sex=sex
        self.age=age
    def eat(self,location):
        print(f'{self._name}正在{location}吃{self.food}')
class Student(Person):
    '''学生类'''

student=Student('shuyyy','男',19)
student.eat("家里")



