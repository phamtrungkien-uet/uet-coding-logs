a=list(map(int,input().split()))
b=0
c=0
d=0
for i in range (0,len(a)):
  if int(a[i])>0:
    b+=1
  if int(a[i])==0:
    c+=1
  if int(a[i])<0:
    d+=1
e=[b,d,c]
g=["positive","negative","zeros"]
ketqua=dict(zip(e[::1],g[::1]))
print(ketqua)