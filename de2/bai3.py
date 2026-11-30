s=input()
dem={}
max_dem=0
dem_kytu=0
for x in s:
    dem[x]=dem.get(x,0)+1
for key,value in dem.items():
    print(f"{key}: {value}")
tu=min(dem,key=lambda x: (-dem[x],x))
print(tu)
for i in range(len(s)):
    if s[i-1]==s[i]:
        dem_kytu+=1
    else:
        dem_kytu=1
    max_dem=max(max_dem,dem_kytu)
print(max_dem)