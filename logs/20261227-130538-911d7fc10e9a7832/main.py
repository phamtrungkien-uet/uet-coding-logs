danhsach=list(input().split())
ketqua=[]
for i in danhsach:
  if i not in ketqua:
    ketqua.append(i)
print(list(*ketqua))