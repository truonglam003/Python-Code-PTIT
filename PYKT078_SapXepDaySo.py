t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    pos = a.index(max(a))
    a.insert(pos, m)
    am, duong = [], []
    for x in a:
        if x < 0: am.append(x)
        else: duong.append(x)
    for x in am: print(x, end = ' ')
    for x in duong: print(x, end = ' ')
    print()