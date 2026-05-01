t = int(input())
for tc in range(t):
    a, b = input(), input()
    x = sorted(a)
    y = sorted(b)
    print('Test ' + str(tc + 1) + ': ', sep = '', end = '')
    if x == y: print('YES')
    else: print('NO')