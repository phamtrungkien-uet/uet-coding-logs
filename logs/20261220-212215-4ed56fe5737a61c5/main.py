a=list(map(int,input().split()))
k=int(input())
d=[]
for i in range (0,len(a)):
  c=int(a[i])
  b=k-c
   d=list(zip(c,b))
   c=c+1
print(d)