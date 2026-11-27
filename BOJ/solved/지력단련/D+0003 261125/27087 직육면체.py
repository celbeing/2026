def sol():
    a, b, c, p = map(int, input().split())
    cnt = 0
    if a%p==0: cnt += 1
    if b%p==0: cnt += 1
    if c%p==0: cnt += 1

    print(1 if cnt > 1 else 0)
    return

for _ in range(int(input())):
    sol()