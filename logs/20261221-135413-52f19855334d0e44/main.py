n=int(input())
max_nt=2
for i in range (2,int(n*0.5)+1):
  for j in range (2,i):
    if i%j==0:
      continue
    else:
      max_nt=i
print(i)
  