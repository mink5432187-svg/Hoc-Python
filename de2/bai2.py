n=int(input())
t=0
m=n
if n<0:
    kt=False
else:
    kt=False
    c=int(n**0.5)
    if c*c==n:
        kt=True
if kt==True:
    print("YES")
else:
    print("NO")
while n>0:
    t+=n%10
    n//=10
print(t)
while m!=0:
    t,m=m,t%m
print(t)