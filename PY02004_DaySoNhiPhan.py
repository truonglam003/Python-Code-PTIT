n, cnt = int(input()), 0
a = list(map(int, input().split()))
for i in range(len(a) - 1):
    if a[i] != a[i + 1]: cnt += 1
print(cnt)