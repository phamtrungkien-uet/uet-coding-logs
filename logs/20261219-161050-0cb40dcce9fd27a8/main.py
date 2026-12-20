a,b,c=map(int,input().split())
if a+b<=c and b+c<=a and c+a<=b or c<=0 or a<=0 or b<=0:
  print("Khong phai tam giac")
elif a==b==c:
     print("Tam giac deu")
elif a==b!=c or b==c!=a or c==a!=b:
     print("Tam giac can")
else:
     print("Tam giac thuong")