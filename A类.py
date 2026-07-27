class teacher():
    name='小花'
    sex='女'
    age='20'

    def __init__(self,name,sex,age):
        self.name=name
        self.sex=sex
        self.age=age

t1=teacher('小猫','男','18')
print(t1.__init__)
print(t1.name)
t2=teacher('小康','男','25')
print(t2.__init__)
print(t2)
