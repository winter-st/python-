class People:
    school='蓝星学院'
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
class Student(People):
    def __init__(self,name,age,gender,score):
        super().__init__(name,age,gender)
        self.score=score
    def play(self):
        print(f'{self.name}play football')

if __name__ == '__main__':
    stu1=Student('shuyyyy',19,'male','99')
    print(stu1)
    stu1.play()