a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[]
for i in range (0,int(a[0])-int(a[1])+1):
  c=b[i:i+int(a[1])]
  min_a=c[0]
  for j in range (0,int(a[1])):
    if int(c[j])<=min_a:
      min_a=c[j]
  print(min_a,end=" ")
  