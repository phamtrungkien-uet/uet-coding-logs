a=input().split()
b=dict(zip(a[::2],a[1::2]))
c=dict(map(reversed,b.items()))
print(c)