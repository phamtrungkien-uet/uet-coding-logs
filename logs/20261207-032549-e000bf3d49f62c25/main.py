def is_perfect_number(x):
   c=0
   for i in range (1,x):
     if x%i==0:
       c=c+i
   if c==x:
         return True
   else:
       return False
x=int(input())
print(is_perfect_number(x))
       