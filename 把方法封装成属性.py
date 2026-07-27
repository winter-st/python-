class People:
    def __init__(self,name,weight,height):
        self.name=name
        self.weight=weight
        self.height=height
    @property
#property是一种特殊的属性，访问它时会执行一段功能（函数）然后返回值
    def bmi(self):
        return self.weight/(self.height**2)

p1=People('shuyyy',50,1.75)
print(p1.bmi())