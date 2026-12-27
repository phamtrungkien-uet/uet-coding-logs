a=eval(input())
chan=sorted([x for x in a if x%2==0])
le=sorted([x for x in a if x%2==1],reverse=True)
print(chan+le)
