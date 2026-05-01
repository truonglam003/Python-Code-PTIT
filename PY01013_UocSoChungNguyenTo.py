from math import *

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

def tongcs(n):
    n = str(n)
    return sum(int(ch) for ch in n)

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        a, b = map(int, input().split())
        tmp = gcd(a, b)
        if nt(tongcs(tmp)): print('YES')
        else: print('NO')