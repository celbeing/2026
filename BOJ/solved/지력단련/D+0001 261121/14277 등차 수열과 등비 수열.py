a, b, c, d, u = map(int, input().split())
count = 0
if a <= u:
    count += 1 + (u - a) // b

while c <= u:
    if c < a or (c-a) % b != 0: count += 1
    c *= d
    if d == 1: break

print(count)