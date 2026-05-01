n, m = map(int, input().split())
a = []
for i in range(n):
    b = list(map(int, input().split()))
    a.append(b)
min_mtx = min(min(row) for row in a)
max_mtx = max(max(row) for row in a)
ans = []
for i in range(n):
    for j in range(m):
        if a[i][j] == max_mtx - min_mtx:
            ans.append([i, j])
if len(ans) == 0: print('NOT FOUND')
else:
    print(max_mtx - min_mtx)
    for i in range(len(ans)):
        print('Vi tri', '[' + str(ans[i][0]) + ']' + '[' + str(ans[i][1]) + ']')