n,k=map(int,input().split())
a=list(map(int,input().split()))
tong=0
dem=1
max_dem=1
dem_nuoc=0
for i in range(n):
    if a[i]%k==0:
        tong+=a[i]
    if i>0 and a[i]>a[i-1]:
        dem_nuoc+=1
l=0
for r in range(1,n):
    if a[r]>a[l]:
        dem+=1
        l+=1
        max_dem=max(max_dem,dem)
    else:
        dem=1
        l+=1
print(tong,dem_nuoc,max_dem)
