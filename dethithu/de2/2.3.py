n,k=map(int,input().split())
a=list(map(int,input().split()))
dem={0:-1}
ket_qua=0
tong=0
for x in a:
    tong+=x
    tong_truoc=k-x
    if tong_truoc in dem:
        ket_qua+=dem[tong_truoc]
    dem[tong]=dem.get(tong,0)+1
print(ket_qua)