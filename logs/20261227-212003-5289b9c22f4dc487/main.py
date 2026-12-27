a=list(map(int,input().split()))
x=int(input())
count=0
for i in a:
  for j in a and j:
    if i+j==x and i!=j:
      count+=1
print(count)