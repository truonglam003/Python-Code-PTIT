t = int(input())
for _ in range(t):
    ok = True
    n = input()
    if len(set(n)) != 2: ok = False
    for i in range(0, len(n) - 2):
        if n[i] != n[i + 2]:
            ok = False
            break
    if ok: print('YES')
    else: print('NO')