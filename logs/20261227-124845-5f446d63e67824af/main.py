danhsach=list(map(input().split()))
ketqua=[]
for i in danhsach:
  if i not in ketqua:
    ketqua.append(i)
print(ketqua)