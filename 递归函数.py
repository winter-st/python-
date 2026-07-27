def foo(n_):
    print('from foo',n_)
    if n_==10:
        return
    foo(n_+1)
foo(0)
#第一个人18岁 后面每个人都比前面那个人大两岁 求第n个人的年龄
def age(n):
    if n==1:
        return 18
    return age(n-1)+2
print(age(2))
#循环和递归
l=[1,[2,[3,100, [4,[5,[6,[7]]]]]]]
def kk(lst):
    for i in lst:
        if type(i) is not list:
            print(i)
        else:
            kk(i)
kk(l)


