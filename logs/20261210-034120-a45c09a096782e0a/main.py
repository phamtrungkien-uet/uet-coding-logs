danhsach=list(map(input().split()))
for i in range (0,len(danhsach)):
    for j in range (0,len(danhsach)):
      if danhsach[i]==danhsach[j]:
         danhsach.remove(danhsach[j])
      i=i+1
print(danhsach)
         