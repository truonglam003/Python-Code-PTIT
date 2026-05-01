from collections import *

t = int(input())
for _ in range(t):
    n,  max_cnt = int(input()), -1e9
    a, tmp = [], []
    for i in range(n):
        x = int(input())
        a.append(x)
    b = Counter(a)
    for i, cnt in b.items():
        if cnt > max_cnt: max_cnt = cnt
    for i, cnt in b.items():
        if cnt == max_cnt: tmp.append(i)
    print(min(tmp)) 