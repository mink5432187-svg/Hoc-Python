n,k=map(int,input().split())
a=list(map(int,input().split()))
max_len=1
vi_tri=1
dem={}
l=0
do_dai=0
for r in range(n):
    
    if a[r] in dem and max(dem.keys())<=k:
        do_dai+=1
    else:
        do_dai=1
        if a[l] in dem:
            dem[a[l]]-=1
        l+=1
    if do_dai>max_len:
        vi_tri=l+1
    max_len=max(max_len,do_dai)
    dem[a[r]]=dem.get(a[r],0)+1
print(max_len, vi_tri)