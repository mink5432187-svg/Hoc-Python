n,s=map(int,input().split())
a=list(map(int,input().split()))
dp=[float('inf')]*(s+1)
dp[0]=0
for i in range(1,s+1):
    for x in a:
        if i>=x:
            dp[i]=min(dp[i],dp[i-x]+1)
if dp[s]==float('inf'):
    print(-1)
else:
    print(dp[s])
