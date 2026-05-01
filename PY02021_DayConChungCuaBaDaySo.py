t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())
    a, b, c = list(map(int, input().split())), list(map(int, input().split())), list(map(int, input().split()))
    ans, x, y, z = [], 0, 0, 0
    while x < n and y < m and z < k:
        if a[x] == b[y] == c[z]:
            ans.append(a[x])
            x += 1
            y += 1
            z += 1
        elif a[x] < b[y]: x += 1
        elif b[y] < c[z]: y += 1
        else: z += 1
    if len(ans) == 0: print('NO')
    else:
        for x in ans: print(x, end = ' ')
        print()