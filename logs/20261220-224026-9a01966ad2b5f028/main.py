a=eval(input())
chan=[]
le=[]
for i in range (0,len(a)):
  if int(a[i])%2==0:
    chan.append(a[i])
  else:
    le.append(a[i])
def bubble_sort(arr,reversed=False):
   for j in range (0,len(arr)):
    for i in range (0,len(arr)-1):
     
     if arr[i]>arr[i+1]:
       arr[i],arr[i+1]=arr[i+1],arr[i]
     elif arr[i]==arr[i+1]:
       continue
   return arr

chan=bubble_sort(chan)
le=bubble_sort(le)
print(chan+le)