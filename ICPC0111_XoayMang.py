t = int(input())
for _ in range(t):
    n, d = map(int, input().split())
    a = list(map(int, input().split()))
    for i in range(d, len(a), 1):
        print(a[i], end = ' ')
    for i in range(0, d, 1):
        print(a[i], end = ' ')
    print()