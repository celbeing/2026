import sys
input = sys.stdin.readline

def solution():
    d = [(1,0), (0,1), (-1,0), (0,-1)]
    r, c = map(int, input().split())
    jungle = [list(map(int, input().split())) for _ in range(r)]
    x, y = 0, 0
    ate = jungle[0][0]
    jungle[0][0] = 0
    while not(x == r-1 and y == c-1):
        n, nx, ny = 0, 0, 0

        for dx, dy in d:
            px, py = x+dx, y+dy
            if 0 <= px < r and 0 <= py < c and n < jungle[px][py]:
                n, nx, ny = jungle[px][py], px, py
        ate += n
        jungle[nx][ny] = 0
        x, y = nx, ny
    print(ate)
solution()