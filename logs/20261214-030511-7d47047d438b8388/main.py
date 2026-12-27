a=input().split()
b=dict(zip(a[::2],map(int,a[1::2])))
k=int(input())

print(b)
