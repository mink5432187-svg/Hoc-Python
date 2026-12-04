from math import isqrt
n=int(input())
dem=0
tong=0
p=[True]*(n+1)
p[0]=False 
if n>1:
    p[1]=False
for i in range(2,isqrt(n)+1):
    if p[i]:
        for j in range(i*i,n+1,i):
            p[j]=False
for i in range(2,n+1):
    if p[i]:
        dem+=1
        tong+=i
print(dem,tong)
