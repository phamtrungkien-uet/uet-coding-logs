def bubble_sort(arr):
   for j in range (0,len(arr)):
    for i in range (0,len(arr)-1):
     
     if arr[i]>arr[i+1]:
       arr[i],arr[i+1]=arr[i+1],arr[i]
     elif arr[i]==arr[i+1]:
       continue
   return arr
arr=list(map(int,input().split()))
print(*bubble_sort(arr))