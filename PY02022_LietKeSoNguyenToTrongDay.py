from collections import *
from math import *

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

n = int(input())
a = list(map(int, input().split()))
b = Counter(a)
for i, cnt in b.items():
    if nt(i): print(i, cnt)