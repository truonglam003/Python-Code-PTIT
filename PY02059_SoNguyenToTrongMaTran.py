from math import *

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

n, m = map(int, input().split())
a = []
for i in range(n):
    b = list(map(int, input().split()))
    a.append(b)
max_tmp, tmpnt = [], []
for i in range(n):
    tmpnt.clear()
    for j in range(m):
        if nt(a[i][j]): tmpnt.append(a[i][j])
    if len(tmpnt) != 0: max_tmp.append(max(tmpnt))

if len(max_tmp) == 0: print("NOT FOUND")
else:
    max_ans = max(max_tmp)
    print(max_ans)
    for i in range(n):
        for j in range(m):
            if a[i][j] == max_ans:
                print('Vi tri', '[' + str(i) + ']' + '[' + str(j) + ']')