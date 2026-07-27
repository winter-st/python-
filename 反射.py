'''
反射：
    在python中反射是指程序运行时动态获取对象的信息，操作对象的属性或方法
    允许代码在体前不知道具体类型或结构的情况下 灵活的交互 是动态语言的核心之一
'''

class People:
    def __init__(self,name):
        self.name=name
    def say_hello(self):
        print(f'hello,{self.name}')

p=People('shuyyy')

#1.反射的核心功能
#python里反射主要通过内置函数和特殊功能实现
#getattr 动态获取对象的属性或方法 gettattr(obj,name)
#根据属性或方法名获取对象的对应值，可以设置默认值，获取不到就会返回默认值，如果不给默认值获取不到会报错
#hasattr 检查对象是否有某个属性或方法 hasattr(obj,name) 返回布尔值

#动态调用方法
method_name='say_hello '
method_name2='say_hello1'
if hasattr(p,method_name):
    func=getattr(p,method_name,None)
    func()


func2=getattr(p,method_name2,None)
if func2:
    func2()
else:
    print(func2)
    print('没有获取方法')


#动态获取属性
attr_name='name'
attr_name2='name2'
print(getattr(p, attr_name, '默认值'))
print(getattr(p, attr_name2, '默认值'))

#dir 获取对象所有的属性和方法
#返回一个包含对象所有属性方法的列表
print(dir(p))

#setattr(obj,name,value) 动态设置对象的属性
#为对象添加或修改属性（如果存在则覆盖）
setattr(p,'age',25)
print(p.age)
setattr(p,'name','winter')
print(p.name)

#delattr(obj,name)动态删除对象属性
delattr(p,'age')
print(hasattr(p,'age'))



#反射的注意事项
'''
1.性能开销：反射的操作通常比直接访问属性或方法慢，因此在一些场景下慎用
2.安全性：动态调用方法或设置属性可能带来安全风险， 尤其是在用户输入时候
3.代码可读性：过度使用反射会使代码难以理解或维护
'''


class Box:
    def __init__(self):
        self.book='python programming'

    def alarm(self):
        print('Alarm ringing')

#常规
box=Box()
print(box.book)
print(box.alarm())

#反射
if hasattr(box,'book'):
    book=getattr(box,'book')
    print(book)
if hasattr(box,'alarm'):
    method1=getattr(box,'alarm')
    method1()