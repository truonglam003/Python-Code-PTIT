from math import *

def nt(n):
    if n < 2:
        return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def csnt(n):
    return n == 2 or n == 3 or n == 5 or n == 7

def check(n):
    for i in range(len(n)):
        if (nt(i) and not csnt(int(n[i]))) or (not nt(i) and csnt(int(n[i]))): return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if check(n): print('YES')
        else: print('NO')