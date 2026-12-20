def bubble_sort(arr):
   for i in range (0,len(arr)):
     
     if arr[i]>arr[i+1]:
       arr[i],arr[i+1]=arr[i+1],arr[i]
     elif arr[i]==arr[i+1]:
       continue
    return arr
arr=list(map(int,input().slplit()))
print(bubble_sort(arr))