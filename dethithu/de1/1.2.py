from math import isqrt
n=int(input())
limit=isqrt(n)
i=1
dem=0
tong=0
max_uoc=1
while i*i<=n:
    if n%i==0:
        
        if i*i==n:
            tong+=1
        else:
            tong+=2
    i+=1
i=1
while i*i<=n:
    if n%i==0:
        if i>1:
            max_uoc=n//i
            break
    i+=1
for i in range(1,limit+1):
    if n%(i*i)==0:
        dem+=1
if n>1:
    print(tong)
    print(dem)
    print(max_uoc)
else:
    print(1)
    print(0)
    print(0)