n, cnt = int(input()), 0
a = list(map(int, input().split()))
for i in range(len(a) - 1):
    for j in range(i, len(a)):
        if a[i] > a[j]: cnt += 1
print(cnt)