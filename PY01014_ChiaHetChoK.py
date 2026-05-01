a, k, n = map(int, input().split())
b_min = ((a // k) + 1) * k - a
if b_min <= 0 or a + b_min > n:
    print(-1)
else:
    ans = list(range(b_min, n - a + 1, k))
    for x in ans: print(x, end = ' ')