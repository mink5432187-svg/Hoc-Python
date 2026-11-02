a=int(input())
z=int(input())
ket_qua=[]
for i in range(a,z):
    if i<2:
        continue
    kt=True
    for j in range(2,i):
        if i%j==0:
            kt=False
            break
    if kt:
        s=0
        t=i
        while t>0:
            s+=i%10
            t//=10
        if s%2==0: 
            ket_qua.append(i)
if len(ket_qua)>0:
    print(*ket_qua)
    print(len(ket_qua))
else:
    print(-1)