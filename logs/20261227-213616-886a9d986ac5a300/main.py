a=list(input().split())

for i in range (0,len(a)):
  for j in range(0,len(a)):
    
      if a[i]<a[j] and a[i]!=a[j]:
         
print(min(a))
  