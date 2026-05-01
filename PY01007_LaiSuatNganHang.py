t = int(input())
for _ in range(t):
    n, x, m = map(float, input().split())
    last, cnt = n, 0
    while last < m:
        last += last * x / 100
        cnt += 1
    print(cnt)