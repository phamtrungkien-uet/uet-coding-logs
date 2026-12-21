def hamming_distance(x: int, y: int):
  count=0
  while x>=0 or y>=0:
    if (x%2)!=(y%2):
       count+=1
    if x==0 and y==0:
       break
  x//2
  y=y//2
  
  return count
      
x, y = map(int, input().split())
print(hamming_distance(x, y))