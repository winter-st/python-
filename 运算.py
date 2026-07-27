tuple_1=(1,2,33)
print(tuple_1[0])
tuple_1=1,2,33
#第二种写法
'''tuple 储存不可变类型数值
可变类型：列表，字典，集合
'''
name="11"
print(id(name))#2180675003312
name='www'
print(id(name))
#字典类型
shuyang_info={
    "name_":'数羊',
    "age":'19',
    "sex":'male',
    "id":'000000223',
    "ft":['小猫','winter'],}
print(shuyang_info)
print(id(shuyang_info))
#修改字典
shuyang_info["age"]=18
print(shuyang_info)
#set 专门用于存储不可变类型的数据而且set会除去重复的可变类型
set_date={'zhanglll','ssss','111','ssss'}
print(set_date) 