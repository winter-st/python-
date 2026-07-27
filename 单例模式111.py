class rectangle:
    def __init__(self,width,length=None):
        self.length=length if length is not None else width
        self.width=width
    def  area(self):
         return self.width*self.length

class square(rectangle):
    def __init__(self,side):
        super().__init__(side,side)
        self.side=side
    def __call__(self, *args, **kwargs):
        print(f'正方形的边长是{self.side}')
    def __str__(self):
        return str(f'正方形面积是{super().area()}')


if __name__=='__main__':
    s=square(5)
    s.__call__()
    print(s)



