n=int(input())
max_nt=2
arr=[]
while n
for i in range (2,n+1):
  if n%i==0:
    arr.append(i)
  for a in arr:
    for b in (2,a):
      if a%b==0:
        break
      else:
        max_nt=a
    
    
print(max_nt)
  