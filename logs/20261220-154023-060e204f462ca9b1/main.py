n=int(input())
k=input()
c=[]

for i in range (1,n+1):
  c.append(i)
for i in c:
    if int(i)%13==0:
       c.remove(i)
       
       c.append(int(c[-1])+1)
print(c)

    