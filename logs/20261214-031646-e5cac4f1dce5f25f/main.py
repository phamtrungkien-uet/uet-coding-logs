n=int(input())
a=input().split()
b=dict(zip(a[::2],map(int,a[1::2])))
c={}
k=int(input())

for key,val in b.items():
  if val>k:
    c[key]=val

print(*c)