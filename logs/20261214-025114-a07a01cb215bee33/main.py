a=input().split()
b=input().split()
c=[]
for i in a:
  if i in b and i not in c:
    c.append(int(i))
print(c)