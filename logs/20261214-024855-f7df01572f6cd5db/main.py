a=input().split()
b=[]
c=[]
for i in range (0,len(a)):
  if int(a[i])%2==0:
    b.append(int(a[i]))
  else:
    c.append(int(a[i]))
print(tuple(b))
print(tuple(c))