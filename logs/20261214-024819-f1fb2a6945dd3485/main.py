a=input().split()
b=[]
c=[]
for i in range (0,len(a)):
  if int(a[i])%2==0:
    b.append(a[i])
  else:
    c.append(a[i])
print(tuple(*b))
print(tuple(*c))