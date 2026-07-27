#1
class Struntil():
    @staticmethod
    def shout(s):
        return s.upper()+"!"
print(Struntil.shout('hello'))

#2
class timetool():
    @staticmethod
    def hm_to_minutes(time_string):
        h,m=map(int,time_string.split(":"))#按冒号分割时间信息，并将部分转化为整数
        return h*60+m
print(timetool.hm_to_minutes("08:40"))

class timetool2():
    @staticmethod
    def hm_to_minutes2(hm:str)->int:
        h,m=map(int,hm.split(":"))
        return h*60+m
print(timetool2.hm_to_minutes2("09:50"))

#3 判断一个字符串是否是合法手机号
import re
class qqqq():
    @staticmethod
    def Qwwww(s:str)->bool:
        return bool(re.fullmatch(r"1[3-9]\d{9}",s))
print(qqqq.Qwwww("15927932975"))
print(qqqq.Qwwww("12345678901"))
# r"..." 表示一个原始字符串(raw string)，这样可以避免反斜杠被当作转义字符
# "1"：匹配开头的数字1
# "[3-9]"：匹配接下来的一个数字，必须是3到9之间的任意一位（共7个可能值）
# "\d{9}"："正正好9位数字"


