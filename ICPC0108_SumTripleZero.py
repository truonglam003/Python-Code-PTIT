def sinh(n, k, a):
    i = k
    while(i > 0 and a[i] == n - k + i): i -= 1
    if i == 0: return False
    else:
        a[i] += 1
        for j in range(i + 1, k + 1): a[j] = a[j - 1] + 1
    return True

t = int(input())
for _ in range(t):
    n, cnt = int(input()), 0
    ans = list(map(int, input().split()))
    a = [1] * 4
    for i in range(1, 4): a[i] = i
    while(True):
        sum = 0
        for i in range(1, 4): sum += ans[a[i] - 1]
        if sum == 0: cnt += 1
        if not sinh(n, 3, a): break
    print(cnt)