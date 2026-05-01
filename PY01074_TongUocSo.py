from math import *

t = int(input())
tong = 0
for _ in range(t):
    n = int(input())
    for i in range(2, isqrt(n) + 1):
        while(n % i == 0):
            tong += i
            n //= i
    if n > 1: tong += n
print(tong)