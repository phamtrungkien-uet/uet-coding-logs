a=list(map(int,input().split()))
chan=[]
le=[]
for i in range (0,len(a)):
  if int(a[i])%2==0:
    chan.append(a[i])
  else:
    le.append(a[i])
