n, m = map(int, input().split())
head = [0] + list(map(int, input().split()))
head[1] = 0
score = [0] * (n+1)
get = [0] * (n+1)
for _ in range(m):
    i, w = map(int, input().split())
    get[i] += w
for i in range(1, n+1):
    score[i] += score[head[i]]+get[i]
print(*score[1:])