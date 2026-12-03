n=int(input())
a=list(map(int,input().split()))
dem=0
tong=0
for i in range(1,n):
    if a[i-1]>a[i] and a[i]<a[i+1]:
        dem+=1
        tong+=a[i]
print(dem,tong)
