a=eval(input())
chan=[]
le=[]
for i in a:
  if i%2==0:
    chan.append(i)
  else:
    le.append(i)
def bubble_sort(chan):
   for j in range (0,len(chan)):
    for i in range (0,len(chan)-1):
     
     if chan[i]>chan[i+1]:
       chan[i],chan[i+1]=chan[i+1],chan[i]
     elif chan[i]==chan[i+1]:
       continue
   return chan
def bubble_sort1(le):
   for j in range (0,len(le)):
    for i in range (0,len(le)-1):
     
     if le[i]<le[i+1]:
      le[i],le[i+1]=le[i+1],le[i]
     elif le[i]==le[i+1]:
       continue
   return le
chan=bubble_sort(chan)
le=bubble_sort1(le)
print(chan+le)


  