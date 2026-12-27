a=list(input().split())
count=0
for i in range (0,len(a)):
  for j in range(0,len(a)):
    
      if i<j and i!=j:
         count+=1
print(count)
  