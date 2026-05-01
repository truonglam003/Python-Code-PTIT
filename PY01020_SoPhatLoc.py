t = int(input())
for _ in range(t):
    n = input()
    if len(n) < 2: print('NO')
    elif n[len(n) - 2] == '8' and n[len(n) - 1] == '6': print('YES')
    else: print('NO')