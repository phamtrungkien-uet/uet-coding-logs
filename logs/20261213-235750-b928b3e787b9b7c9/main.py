a=tuple(map(int,input().split()))
k=int(input())
b=list(a)
if len(b)>0:
    for i in range (0,k):
        b.append(b[0])
        b.pop(0)
c=tuple(b)
print(c)
  
  
