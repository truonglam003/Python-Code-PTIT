n, m = map(int, input().split())
hang, cot = n, m
a = []
for _ in range(n):
    b = list(map(int, input().split()))
    a.append(b)
if hang > cot:
    idx = 0
    while hang > cot:
        a.pop(idx)
        hang -= 1
        idx += 1
    for i in range(cot):
        for j in range(cot):
            print(a[i][j], end = ' ')
        print()
elif hang < cot:
    idx = 1
    while hang < cot:
        for row in a: row.pop(idx)
        cot -= 1
        idx += 1
    for i in range(hang):
        for j in range(hang):
            print(a[i][j], end = ' ')
        print()
else:
    for i in range(n):
        for j in range(m):
            print(a[i][j], end = ' ')
        print()