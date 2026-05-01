from collections import *

t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = Counter(a)
    for key, cnt in b.items():
        if cnt % 2 == 1: print(key)