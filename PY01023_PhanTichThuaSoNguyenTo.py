from math import *

def phantich(n):
    print('1 * ', end = '')
    for i in range(2, isqrt(n) + 1):
        cnt = 0
        while n % i == 0:
            cnt += 1
            n //= i
        if cnt > 0:
            print(str(i) + '^' + str(cnt), end = '')
            if n != 1: print(' * ', end = '')
    if n > 1: print(str(n) + '^1')
    else: print()

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = int(input())
        phantich(n)