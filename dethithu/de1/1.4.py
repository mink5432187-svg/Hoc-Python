from bisect import bisect_right
n,k=map(int,input().split())
a=list(map(int,input().split()))
def sinh_tong(a):
    tong=[0]
    for x in a:
        moi=[]
        for s in tong:
            moi.append(s+x)
        tong+=moi
    tong.sort()
    return tong
mid=n//2
l=sinh_tong(a[:mid])
r=sinh_tong(a[mid:])
max_tong=0
for x in l:
    pos=bisect_right(r,k-x)-1
    if x+r[pos]<=k:
        max_tong=max(max_tong,x+r[pos])
print(max_tong)