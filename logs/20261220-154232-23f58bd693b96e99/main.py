n=int(input())
k=input()
c=[]

for i in range (1,n+1):
  c.append(i)
for i in c:
    if int(i)%13==0:
       c.remove(i)
       
       c.append(int(c[-1])+1)
if len(c)%2==0:
  if k=="L":
    print(int(c[-2]))
  if k=="R":
    print(int(c[-1]))
if len(c)%2==1:
  if k=="L":
    print(int(c[-1]))
  if k=="R":
    print(int(c[-2]))
  
     

    