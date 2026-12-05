import sys
from heapq import heappush, heappop
input = sys.stdin.readline

n, q = map(int, input().split())
head = [i for i in range(n+1)]
size = [1] * (n+1)
big_tree = []

def find(x):
    k = x
    while head[k] != k:
        k = head[k]
    head[x] = k
    return k

def union(a, b):
    A, B = find(a), find(b)
    if A == B or A*B == 0:
        head[A] = 0
        head[B] = 0
        return 0
    elif A < B:
        head[B] = A
        size[A] += size[B]
        heappush(big_tree, (-size[A], A))
    else:
        head[A] = B
        size[B] += size[A]
        heappush(big_tree, (-size[B], B))
    return 1


for i in range(1, n+1):
    heappush(big_tree, (-1, i))
for _ in range(q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        u, v = query[1:]
        union(u, v)
    else:
        while head[big_tree[0][1]] != big_tree[0][1]:
            heappop(big_tree)
        head[big_tree[0][1]] = 0
        print(heappop(big_tree)[1])