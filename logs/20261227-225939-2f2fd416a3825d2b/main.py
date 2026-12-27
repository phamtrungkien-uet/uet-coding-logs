a=list(input().strip())
d=["1","2","3","4","5","6","7","8","9"]
c=[]
for i in range (0,len(a)):
   if a[i] in d:
     c.append(a[i])
tong=0

for i in range (0,len(c)):
  tong+=int(c[i])
print(tong,int(tong/len(c)))
  
     