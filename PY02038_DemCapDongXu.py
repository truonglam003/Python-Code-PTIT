def socap(cnt):
    return cnt * (cnt - 1) // 2

n = int(input())
a, cap = [], 0
for i in range(n):
    b = list(input().strip())
    a.append(b)
for x in a:
    cnt = x.count('C')
    if cnt >= 2: cap += socap(cnt)
for j in range(n):
    cnt = 0
    for i in range(n):
        if a[i][j] == 'C':
            cnt += 1
    if cnt >= 2:
        cap += socap(cnt)
print(cap)