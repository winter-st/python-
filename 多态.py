'''
多态：
    在python中指不同对象对同一个方法做出的不同相应
    核心思想：像就行
    不强制要求对象必须存在继承关系
多态的实现方式：
1.基本继承基础
2.基于鸭子类型的多态 无继承关系
'''
#1.基本继承基础
class Animal:
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return '汪汪汪'
class Cat(Animal):
    def speak(self):
        return '喵喵喵'

def animal_speak(obj):
    '''
    自定义多态函数
    :param obj:
    :return:
    '''
    #检查对象是否实现了speak
    if hasattr(obj,'speak'):
        #调用对象的speak方法
        return obj.speak()
    else:
        pass

dog=Dog()
cat=Cat()
print(animal_speak(dog))
print(animal_speak(cat))


#2.基于鸭子类型的多态
class Filewriter:
    def write(self,content):
        print(f'写入文件：{content}')

class Networkwriter:
    def write(self,content):
        print(f'发送网络:{content}')
    def __len__(self):
        return 10

def writer_something(obj,content):
    if hasattr(obj,'write'):
        return obj.write(content)
    else:
        pass
file=Filewriter()
net=Networkwriter()
writer_something(file,'hello')
writer_something(net,'world')

#3.python内置方法多态的体现
#len()
s='hello'
print(len(s))#s.__len__()
print(len(net))