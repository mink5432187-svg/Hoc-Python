n,s=map(int,input().split())
a=list(map(int,input().split()))
max_len=0
tong=0
vi_tri=0
l=0
do_dai=0
for r in range(n):
    tong+=a[r]
    while tong>s:
        tong-=a[l]
        l+=1
    do_dai=r-l+1
    if do_dai>max_len:
        max_len=do_dai
        vi_tri=l+1
print(max_len,vi_tri)
