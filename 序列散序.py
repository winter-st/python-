'''
有序：字符串 列表 元组
无序：字典 集合其他基本上为无序
有序类型
1.具有下标
'''
name='shuyang'
print(name[2])
list_q=[1,23,3]
print(list_q[0])
tuple_q=(1,2,3)
print(tuple_q[1])
'''切片
在序列类型中通过下标获取多个值或者某个区域的值
切片使用
序列名[index]直接获取对应位置的值
序列名[下标:下标]
数据复制
步长 序列名[起点下表:终点下标:步长] 
负步长表示从序列的末尾向前取值
单独限制一个范围的负数切片
遵循左闭右开原则
'''
list_date=[5,4,3,2,1]
print(list_date[1:4])
print(list_date[:4])
print(list_date[:])
print(list_date[1:4:2 ])
#单独限制一个范围的负数切片
print(list_date[::-1])#反序
print(list_date[:-3:])#[5, 4]
print(list_date[:-3:-1])#[1, 2]
#获取一个区间的反向切片
print(list_date[1:3:-1])#[]
#起点小于终点，步长为负数 此时的负数表示反方向
print(list_date[3:2:-1])#[2]