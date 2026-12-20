a=0
b=1
def fib(n: int) -> int:
  if n==0:
     return 0
  if n==1:
    return 1
  a,b=b,a+b
  return a
     
    

n = int(input())

print(fib(n))