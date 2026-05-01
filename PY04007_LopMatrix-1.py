t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = []
    for i in range(n):
        b = list(map(int, input().split()))
        a.append(b)
    a_t = [[row[i] for row in a] for i in range(m)]
    c = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(m):
                c[i][j] += a[i][k] * a_t[k][j]
    for i in range(n):
        for j in range(n):
            print(c[i][j], end = ' ')
        print()