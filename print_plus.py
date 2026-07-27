import inspect
from typing import Optional,Any
#颜色映射表
COLOR_MAP={
    "black":"\033[30m",
    "red":"\033[31m",
    "green":"'\033[32m",
    "yellow":"\033[33m",
    "blue":"\033[34m",
    "purple":"\033[35m",
    "cyan" :"\033[36m",
    "white":"\033[37m",
    "reset":"\033[0m"
}
def colored_print(*args:Any,
                  color:Optional[str]='green',
                  line_number:bool=True,
                  sep:str="",
                  end:str="\n"
):
    #获取行号
    flame=inspect.currentframe()
    caller_flame =flame.f_back if flame else None
    line=caller_flame.f_lineno if caller_flame else "未知行号"
    #perfix
    prefix=""
    if line_number:
        prefix+=f"[line{line}]"
    if color:
        color_code =COLOR_MAP.get(color.lower(),COLOR_MAP['reset'])
        prefix=f'{color_code}{prefix}'
    context=sep.join(map(str,args))
    print(f"{prefix}{context}{COLOR_MAP['reset']}",end=end)

if __name__=='__main__':
    colored_print('1111',color='red')