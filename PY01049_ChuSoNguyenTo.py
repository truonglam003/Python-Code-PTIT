from math import *

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        nto, notnto = 0, 0
        for x in n:
            if x == '2' or x == '3' or x == '5' or x == '7': nto += 1
            else: notnto += 1
        if nt(len(n)) and nto > notnto: print('YES')
        else: print('NO')