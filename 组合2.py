class People():
    HP=100

    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

class Teacher(People):
    def __init__(self,name,age,gender,):
        super(Teacher, self).__init__(name,age,gender)
        self.courses=[]
#用courses=[]下面列表里第二个列表是['1', '2']
#用self.courses=[]就不会有这种情况

    def tell_course(self):
        for i in self.courses:
            i.tell_info()

    def tell_stu(self):
        for i in self.stu:
            i.tell_name()



if __name__ == '__main__':
    t1 = Teacher("小明", 30, "男")
    print(t1)
    t1.courses.append('1')
    print(t1.courses)
    t2 = Teacher("小花", 29, "女")
    t2.courses.append('2')
    print(t2.courses)