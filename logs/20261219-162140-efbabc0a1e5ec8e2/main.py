def fib(n: int) -> int:
    fib(0)==0
    fib(1)==1
    fib(n)==fib(n-1)+fib(n-2)
    return fib(n)

n = int(input())

print(fib(n))