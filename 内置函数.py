'''
1.abs绝对值
2.all判断可迭代对象中的所有元素是否都满足某个条件 检查布尔值
3.any检查迭代对象中是否至少有一个ture的元素，有一个真结果就是真
4.字符编码 ord()把字符转化为编码 chr()把编码转化为字符  只能输入单字符
    Ascii是Unicode的子集
    对于Ascii码（字母，数字）   ord返回的是Ascii
    对于非Ascii（中文，日文，表情） ord返回的是Unicode
5.zip()将多个可迭代对象中对应的元素打包成一个个元组
6.exec()用于动态执行python代码
'''
#abs
a=abs(-5)
print(a)
b=abs(-1.5)
print(b)

#all
num=[1,2,3,4,5]
res=all(x>0 for x in num )
print(res)
list0=[]#空列表 列表里面没有一个元素不满足条件
res2=all(list0)
print(res2)


#any
list1=[0,False,None,'',5]
res3=any(list1)
print(res3)
elist=[]
res4=any(elist)
print(res4)


#ord chr
ppp=ord('a')
pp=ord('小')+ord('明')
print(ppp)
print(pp)
print(chr(ppp))
print(chr(ord('小'))+chr(ord('明')))

#zip
#按最短的取，匹配不上的丢弃
lista=[1,2,3]
listb=['a','b','c']
zipped=zip(lista,listb)
print(list(zipped))
keys=['name','age','city']
values=['shuyyy',19,'shishou']
zip_=zip(keys,values)
dic_=dict(zip_)
print(dic_)


#exec
code="""
x=5
y=10
print(f'x+y={x+y}')
"""
exec(code)
exec("x=11",globals())
print(x)
exec(input('请输入想执行的代码:'))

