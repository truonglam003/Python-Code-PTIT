t = int(input())
for _ in range(t):
    n, cnt = int(input()), 0
    a = list(map(int, input().split()))
    res = [False] * (max(a) + 1)
    for x in a:
        res[x] = True
    for i in range(min(a), max(a) + 1):
        if not res[i]: cnt += 1
    print(cnt)