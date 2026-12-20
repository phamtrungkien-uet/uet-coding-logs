a,b=map(int,input().split())
c=0
if a>b:
  print("Error")
else:
  for i in range (a,b+1):
     if i>=2:
        for j in range (2,i):
            if i%j==0:
               break
        else:
           c=c+j
      
print(c)