#sep分隔符
print(2025,4,8,sep='-')
#格式化输出
'''
变量占位符
%d int
%f float
%s str 
'''
age=18
sex='男'
print('我今年age岁')
print('我今年%d岁' %age)
#print('我今年%d岁,性别%s' %age,sex)
#多个变量占位符要用括号包起来
print('我今年%d岁,性别%s' %(age,sex))
'''str,format
'字符{}字符'.format(参数)
'字符{num}{num}字符'.format(参数)num表示参数位置        
'''
print('我今年{}岁,性别{}'.format(age,sex))
print('我今年{1}岁,性别{0}'.format(sex,age))

#f-strings
print(f'我今年{age}岁,性别{sex}')