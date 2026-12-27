danhsach=list(input().split())
ketqua=[]
for i in danhsach:
  if int(i) not in ketqua:
    ketqua.append(i)
print(ketqua)