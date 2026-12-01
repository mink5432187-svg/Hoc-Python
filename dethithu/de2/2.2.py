n=int(input())
if n!=1:
    dem=set()
    max_ts=0
    i=2
    tong_ts=0
    while i*i<=n:
        while n%i==0:
            dem.add(i)
            tong_ts+=i
            max_ts=i
            n//=i
        i+=1
    if n!=1:
        tong_ts+=n
        dem.add(n)
        max_ts=n
    print(len(dem))
    print(tong_ts)
    print(max_ts)
else:
    print(0)
    print(0)
    print(0)