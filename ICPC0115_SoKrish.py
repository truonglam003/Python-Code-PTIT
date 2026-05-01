from math import *

def gt(n):
    if n == 0: return 1
    return n * gt(n - 1)

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        sum = 0
        for x in n:
            sum += gt(int(x))
        if sum == int(n): print('Yes')
        else: print('No')