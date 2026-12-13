a=input().split()
b=dict(zip(a[::2],map(int,a[1::2])))
k=int(input())
c={}
for key,val in b.items():
  if val>key:
    c[key]=val

print(c)
