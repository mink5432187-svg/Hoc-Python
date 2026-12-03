n=int(input())
dem=0
tong=0
t=n
for i in range(1,int(n**0.5)+1):
    if n%i==0:
        dem+=1
        tong+=i
        j=t//i
        if i!=j :
            tong+=j
            dem+=1
print(dem,tong)
