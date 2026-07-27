'''
指某个属性的值是另外一个对象
'''
class foo:
    xxx=100
class bar():
    yyy=200
    def zzz(self):
        print('我是bar的实例方法')

ojb=foo()
ojb2=bar()
ojb.attr=ojb2
print(ojb.attr)
print(ojb2.yyy)

class People():
    HP=100

    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

class Teacher(People):
    def __init__(self,name,age,gender):
        super(Teacher, self).__init__(name,age,gender)
        self.courses=[]
        self.stu=[]

    def tell_course(self):
        for i in self.courses:
            i.tell_info()

    def tell_stu(self):
        for i in self.stu:
            i.tell_name()

class Student(People):
    def __init__(self,name,age,gender):
        super(Student, self).__init__(name,age,gender)

    def tell_name(self):
        print(self.name)

class Course:
    def __init__(self,c_name):
        self.c_name=c_name

    def tell_info(self):
        print(f'课程名称：{self.c_name}')



if __name__=='__main__':
    t1=Teacher("小明",30,"男")
    print(t1)
    course_1=Course('python')
    course_2=Course('c++')
    t1.courses.append('1')
    print(t1.courses)
    t2=Teacher("小花",29,"女")
    t2.courses.append(course_2)
    print(t2.courses)