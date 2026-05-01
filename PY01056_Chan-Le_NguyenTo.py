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
        n = list(map(int, input()))
        ok = True
        if not nt(sum(n)): ok = False
        else:
            for i in range(len(n)):
                if (i % 2 == 0 and n[i] % 2 == 1) or (i % 2 == 1 and n[i] % 2 == 0):
                    ok = False
                    break
        if ok: print('YES')
        else: print('NO')