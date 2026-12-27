a=input().split()
count={}
for item in a:
  if item in count:
    count[item]+=1
  else:
    count[item]=1
print(count)