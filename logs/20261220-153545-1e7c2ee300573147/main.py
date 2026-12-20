n=int(input())
k=input()
c=[]
d=0
for i in range (1,n+1):
  c.append(i)
  for i in c:
    if int(i)%13==0:
       c.remove(i)
       d+=1
       c.append(int(c[-1])+d)
print(c)

    