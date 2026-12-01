n=int(input())
a=[]
for _ in range(n):
    s,e=map(int,input().split())
    a.append((s,e))
a.sort(key=lambda x:x[1])
dem=1
thoi_gian=a[0][1]
for dau,ket in a[1:]:
    if dau>=thoi_gian:
        dem+=1
        thoi_gian=ket
print(dem)
