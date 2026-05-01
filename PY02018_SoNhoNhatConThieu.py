n = int(input())
a = list(map(int, input().split()))
res = [False] * (n + 2)
for x in a:
    if 1 <= x <= n: res[x] = True
for i in range(1, n + 1):
    if not res[i]:
        print(i)
        break
else: print(n + 1)