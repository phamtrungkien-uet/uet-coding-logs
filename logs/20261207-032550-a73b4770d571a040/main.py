def index_of_k(arr, k):
    for i in range (0,len(arr)):
       if k==int(arr[i]):
         return i+1
    return -1  


arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))