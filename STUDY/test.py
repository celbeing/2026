def sol():
    n = int(input())
    a, b, c, r, d = 0, 0, 0, 0, 0
    for _ in range(n):
        x, y, z, p = map(int, input().split())
        r += p-d
        d = p
        if a < x:
            r -= x-a
            a = x
        if b < y:
            r -= y-b
            b = y
        if c < z:
            r -= z-c
            c = z
        if r < 0:
            return 0
    return 1

for _ in range(int(input())):
    print('YES' if sol() else 'NO')