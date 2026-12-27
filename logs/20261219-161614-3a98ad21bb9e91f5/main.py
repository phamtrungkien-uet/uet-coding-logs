a,b=map(int,input().split())
c=0
if a>b:
  print("Error")
else:
  for i in range (a,b+1):
    for j in range (2,i):
      if i%j!=0:
        continue
      else:
        c=c+j
    else:
      print(0)
print(c)