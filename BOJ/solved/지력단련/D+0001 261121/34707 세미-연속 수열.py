from heapq import heappush, heappop

n, k = map(int, input().split())
a = list(map(int, input().split()))

s = set(a[:k])
minh, maxh = [], []
for i in range(k):
    heappush(minh, a[i])
    heappush(maxh, -a[i])

if -(maxh[0]+minh[0]) == k-1:
    print('YES')
    print(*a[:k])
else:
    for i in range(k, n):
        s.add(a[i])
        s.discard(a[i-k])
        heappush(minh, a[i])
        heappush(maxh, -a[i])
        while not(minh[0] in s): heappop(minh)
        while not(-maxh[0] in s): heappop(maxh)
        if -(maxh[0]+minh[0]) == k-1:
            print('YES')
            print(*a[i-k+1:i+1])
            break
    else:
        print('NO')