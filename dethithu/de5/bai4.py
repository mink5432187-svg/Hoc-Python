n=int(input())
a=[]
for _ in range(n):
    l,r=map(int,input().split())
    a.append((l,r))
a.sort()
tong=0
dem=1
t=[a[0]]
for r in a[1:]:
    l=t[-1]
    if r[0]<=l[1]:
        t[-1]=(l[0], max(l[1], r[1]))
    else:
        dem+=1
        t.append(r)
for l,r in t:
    tong+=r-l+1
print(dem,tong)
