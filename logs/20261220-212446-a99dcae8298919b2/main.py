def count_occurrences(arr: list, x: int) -> int
    count=0
    for i in range (0,len(arr)):
      if int(arr[i])==x:
        count+=1
    return count
arr=list(map(input().split()))
x=int(input())
print(count_occurrences(arr: list, x: int))
        