a=input().split()
b=input().split()
c=[]
if len(b)==0 or len(a)==0:
  print(c)
else:
 for i in a:
  if i in b and i not in c:
    c.append(i)
print(c)