n,k=map(int,input().split())
a=list(map(int,input().split()))
dem={0:1}
ket_qua=0
tong=0
for i in range(n):
    tong+=a[i]
    if tong-k in dem:
        ket_qua+=dem[tong-k]
    dem[tong]=dem.get(tong,0)+1
print(ket_qua)
