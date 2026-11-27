n = int(input())
a = list(map(int, input().split()))
if sum(a) % 3: print('NO')
else:
    one, even = 0, 0
    for k in a:
        if k == 1: one += 1
        elif k & 1: even += (k-3)//2
        else: even += k//2
    if one > even: print('NO')
    else: print('YES')