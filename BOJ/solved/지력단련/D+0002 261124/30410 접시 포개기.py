n = int(input())
a = list(map(int, input().split()))

b = []
idx = 0
flag = 1
cnt= 0
while idx < n:
    if a[idx] == flag:
        idx += 1
        cnt += 1
    else:
        b.append(cnt)
        flag = a[idx]
        cnt = 1
        idx += 1
b.append(cnt)
if flag == 2:
    b.append(0)

c = []
c.append(b[0]>>1 if b[0] & 1 else 0)
idx = 1
cnt = 0 if b[0] & 1 else b[0]>>1
while idx < len(b):
    if idx & 1:
        cnt += b[idx]
    else:
        if b[idx] & 1:
            c.append(cnt)
            c.append(b[idx]>>1)
            cnt = 0
        else:
            cnt += b[idx]>>1
    idx += 1
c.append(cnt)
if len(c)%2 == 0: c.append(0)

l = 0
for i in range(1, len(c), 2):
    l = max(l, c[i]+c[i-1]+c[i+1])

res = 1
while res <= l:
    res <<= 1

print(res)