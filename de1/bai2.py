n=int(input())
dem=0
tong=0
i=1
while i*i<=n:
    if n%i==0:
        if i*i==n:
            dem+=1
        else:
            dem+=2
    i+=1
if n<=1:
    kt=False
elif n<=3:
    kt=True
elif n%2==0 or n%3==0:
    kt=False
else:
    kt=True
    for i in range(5,int(n**0.5)+1,6):
        if n%i==0 or n%(i+2)==0:
            kt=False
            break
if kt==True:
    print("YES")
else:
    print("NO")
print(dem)
if dem==4:
    print("YES")
else:
    print("NO")