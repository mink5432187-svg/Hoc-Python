n,k=map(int,input().split())
a=list(map(int,input().split()))
def check(mid):
    tong=0
    dem=1
    for x in a:
        if tong+x<=mid:
            tong+=x
        else:
            tong=x
            dem+=1
    return dem<=k
l=max(a)
r=sum(a)
ans=r
while l<=r:
    mid=(l+r)//2
    if check(mid):
        ans=mid
        r=mid-1
    else:
        l=mid+1
print(ans)
