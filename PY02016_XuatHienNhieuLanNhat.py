from collections import *

t = int(input())
for _ in range(t):
    n,  max_cnt = int(input()), -1e9
    a, tmp = list(map(int, input().split())), []
    b = Counter(a)
    for i, cnt in b.items():
        if cnt > max_cnt and cnt > n / 2: max_cnt = cnt
    if max_cnt <= 0: print('NO')
    else:
        for i, cnt in b.items():
            if cnt == max_cnt: tmp.append(i)
        print(min(tmp))