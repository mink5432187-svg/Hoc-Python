n=int(input())
a=list(map(int,input().split()))
dem={}
for x in a:
    dem[x]=dem.get(x,0)+1
for key,value in dem.items():
    
    gia_tri=min(key,key=lambda  x: (-x[1],x[0]))
print(gia_tri)