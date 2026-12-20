a=input().split()
b=0
c=0
d=0
for i in range (0,len(a)):
  if int(a[i])<0:
    b+=1
    print(b,c,d)
  if int(a[i])>0:
    c+=1
    print(b,c,d)
  if int(a[i])==0:
    d+=1
    print(b,c,d)
f=[b,c,d]
e=["positives","negatives","zeros"]
g=dict(zip(e[::1],f[::1]))
print(g)