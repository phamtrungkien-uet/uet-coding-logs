n=list(map(str,input().split()))
for a in range (0,len(n)**2) :
  for i in range (0,len(n)-1):
 
    if len(n[i])>len(n[i+1]):
      n[i],n[i+i]=n[i+1],n[i]
print(*n)
  

  