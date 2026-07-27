#while 不确定循环次数时使用
num=0
while num<10:
    num+=1
    print('你好',num)


fruits=['apple','banana','orange','grape','cherry']
for i in fruits:
    print(f'现在的水果是{i}')


info={
    'name' :'shuyang',
    'age' :'19',
    'sex':'男'
}
for key in info:
    print(f'此时的key为{key}，此时的value为{info[key]}')

#range(起点，终点，步长)