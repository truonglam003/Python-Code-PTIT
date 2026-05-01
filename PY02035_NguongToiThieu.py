from collections import *

s, k, a, n = input(), int(input()), [], 0
if len(s) % 2 == 0: n = len(s)
else: n = len(s) - 1
for i in range(0, n, 2):
    tmp = s[i] + s[i + 1]
    num = int(tmp)
    a.append(num)
tmp = Counter(a)
ans = []
for key, val in tmp.items():
    if val >= k: ans.append([key, val])
if len(ans) == 0: print('NOT FOUND')
else:
    ans.sort()
    for x in ans: print(*x)