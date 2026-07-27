ren=range(0,5)
print(ren[0])
try:
    ren[0]=1
except Exception as e:
    print(e)
print(list(ren))