a=list((input().strip()))
d=[]
for i in range (0,len(a)):
    if type(int(a[i]))==int:
      d.append(int(a[i]))
print(d)
      