n = int(input())
for i in range(n):
    s = list(map(str, input().split()))
    cnt = 0
    for x in s:
        cnt += len(x)
        if cnt <= 100: print(x, end = ' ')
        cnt += 1
    print()