n=int(input())
a=list(map(int,input().split()))
dem={}
s=set(a)
for x in a:
    dem[x]=dem.get(x,0)+1
gia_tri,so_lan=min(dem.items(),key=lambda x:(-x[1],x[0]))
print(so_lan,gia_tri,len(s))
