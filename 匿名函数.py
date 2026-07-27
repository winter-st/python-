'''
匿名函数是指没有显示名称的函数
用lambda来定义
lambda [参数]：表达式
'''
#定义一个简单的匿名函数
add=lambda x,y:x+y
result=add(3,5)
print(result)
print((lambda x,y:x+y)(3,5))
#匿名函数作为参数

#使用map()对列表每个元素求平方
#map()对可迭代对象进行函数操作
number1=[1,2,3,4,5]
sq=list(map(lambda x:x**2,number1 ))
print(sq)

#使用filter()过滤列表中的偶数
#filter用于对可迭代对象中的元素进行筛选
number2=[1,2,3,4,5,6]
evens=list(filter(lambda x:x%2==0,number2))
print(evens)

#比较薪水
salaries={
    '小明':300000,
    '小红':30000,
    '小华':3000
}
ming=ord('明')
hong=ord('红')
hua=ord('华')
print(ming,hong,hua)
print(max(salaries))#默认比较键
print(max(salaries.values()))
def func(name):
    return salaries[name]
print(max(salaries,key=func))
print(max(salaries,key=lambda name:salaries[name]))
res=sorted(salaries)
print(res)
res1=sorted(salaries,key=lambda name:salaries[name])
print(res1)
res2=sorted(salaries,key=lambda name:salaries[name],reverse=True)
print(res2)