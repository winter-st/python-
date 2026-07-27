class foo1:
    xxx=444
class foo2(foo1):
    xxx=333
class foo3(foo2):
    xxx=222
ojb=foo3()
print(ojb.xxx)
