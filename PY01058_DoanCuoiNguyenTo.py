from math import *

def nt(n):
    if n < 2:
        return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        tmp = int(n[len(n) - 4 : len(n)])
        if nt(tmp): print('YES')
        else: print('NO')