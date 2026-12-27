n=int(input())
max_nt=1
for i in range (2,n+1) :
    if n%i==0:
       nguyen_to=True
       for a in range (2,int(i**0.5)+1):
           if i%a==0:
               nguyen_to=False
               break
       if nguyen_to:
         max_nt=i
print(max_nt)
