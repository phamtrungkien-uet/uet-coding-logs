a=list(map(int,input().split()))
count=0
for i in a:
  for j in a:
    if i<j and i!=j:
      count+=1
print(count)
  