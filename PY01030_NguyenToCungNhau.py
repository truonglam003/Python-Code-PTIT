from math import *

n, k = map(int, input().split())
start = 10 ** (k - 1)
end = 10 ** k - 1
cnt = 0
for i in range(start, end):
    if gcd(n, i) == 1:
        print(i, end = ' ')
        cnt += 1
    if cnt % 10 == 0: print()