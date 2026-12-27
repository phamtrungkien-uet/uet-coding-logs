def sum_of_digits(n):
   c=0
   for i in range (0,len(n)):
     c=c+int(n[i])
   return c
n=input()
print(sum_of_digits(n))