n, duoi, tren = int(input()), 0, 0
a = []
for i in range(0, n):
    b = list(map(int, input().split()))
    a.append(b)
k = int(input())
for i in range(1, n):
    for j in range(0, i):
        duoi += a[i][j]
for i in range(n - 1):
    for j in range(i + 1, n):
        tren += a[i][j]
diff = abs(duoi - tren)
if diff <= k: print('YES')
else: print('NO')
print(diff)

# 136 178