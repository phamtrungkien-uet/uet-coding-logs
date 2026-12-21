n=int(input())
max_nt=2
arr=[]
if n==2:
   print(n)
   break
if n==1:
  print(1)
  
  
for i in range (2,n):
  if n%i==0:
    arr.append(i)
  for a in arr:
    for b in (2,a):
      if a%b==0:
        break
      else:
        max_nt=a
    
    
print(max_nt)
  