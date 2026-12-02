import heapq
n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v, w = map(int, input().split())
    g[u].append((v, w))
    g[v].append((u, w))
INF = 10**18
dist = [INF] * (n +1)
dist[1] = 0
pq = [(0, 1)]
while pq:
    d, u = heapq.heappop(pq)
    if d != dist[u]:
        continue
    for v, w in g[u]:
        nd = d + w
        if nd<dist[v]:
            dist[v] = nd
            heapq.heappush(pq, (nd,v))
if dist[n]==INF:
    print(-1)
else:
    print(dist[n])
