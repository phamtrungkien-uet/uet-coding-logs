a=input().split()
b=input().split()
c=[]
for i in a:
  if i in b:
    c.append(i)
print(c)