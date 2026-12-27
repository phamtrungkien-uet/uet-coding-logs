def process_scores(data): 
    if len(data)==0:
      return(0.0,[])
    tong_diem=0
    for ten in data:
      diem=ten[1]
      tong_diem=tong_diem+diem
    diem_tb=round(tong_diem/len(data),2)
    ds=[]
    for ten in data:
      ten_thoaman=ten[0]
      diem=ten[1]
      if diem>=diem_tb:
        ds.append(ten_thoaman)
    ds.sort()
    return(diem_tb,ds)

data = eval(input())
print(str(process_scores(data)).replace("'",'"'))