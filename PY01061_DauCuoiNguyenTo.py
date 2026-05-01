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
        if len(n) < 4: print('NO')
        elif nt(int(n[0 : 3])) and nt(int(n[len(n) - 3 : len(n)])): print('YES')
        else: print('NO')