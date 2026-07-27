tup=(1,2,3)
a,b,c=tup
print(a,b,c)
list1=['apple','banana','orange']
x,y,z=list1
print(x,y,z)
num=[1,2,3,4,5]
first,*middle,last=num
print(first,middle,last)
print(middle)
info=('shuyyy',19,['python','java'])
name,age,[lang1,lang2]=info
print(name,age,lang1,lang2)
'''字典拆包'''
dic={'name':'shuyyy','age':19}
keys1=[*dic]
keys2= list(dic.keys())
print(keys1,keys2)
def func(name_,age_):
     print(f'name:{name_},age:{age_}')
llll={'name_':'winter','age_':24}
func(**llll)
func(name_='winter',age_=24)
