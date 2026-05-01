t = int(input())
for _ in range(t):
    n = list(map(int, input().strip()))
    n = n[::-1]
    for i in range(0, len(n) - 1):
        if n[i] >= 5:
            n[i + 1] += 1
        n[i] = 0
    n = n[::-1]
    for x in n: print(x, end = '')
    print()