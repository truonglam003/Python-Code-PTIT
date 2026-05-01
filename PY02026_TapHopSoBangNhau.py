n, m = map(int, input().split())
a, b = list(set(map(int, input().split()))), list(set(map(int, input().split())))
if len(a) != len(b): print('NO')
else:
    a.sort()
    b.sort()
    if a == b: print('YES')
    else: print('NO')