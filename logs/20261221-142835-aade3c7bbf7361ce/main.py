n=int(input())
max_nt=2
arr=[]
for i in range (2,n+1):
  if n%i==0:
    arr.append(i)
    print(arr)
  for a in arr:
    for b in (2,a+1):
      if a%b==0:
        break
      else:
        max_nt=a
    
print(max_nt)
  