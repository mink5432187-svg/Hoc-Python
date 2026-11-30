n=int(input())
a=list(map(int,input().split()))
a.sort()
print(a[-1],a[0])
def check(mid):
    return mid>=8
l=0
r=n-1
while l<=r:
    mid=a[r]
    if check(mid):
        r-=1
    else:
        l+=1
print(n-l)