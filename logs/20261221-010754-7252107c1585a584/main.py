def is_isomorphic(a: str, b: str) -> bool:
  if len(a)!=len(b):
    return False
  n=len(a)
  for i in range(n):
    for j in range(i):
      if (a[i]==a[j])!=(b[i]==b[j]):
         return False
  return True
a,b=input().split()
print(is_isomorphic(a,b))
for i in range (3):
  print(i)
      