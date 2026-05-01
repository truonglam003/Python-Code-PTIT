import math

def nt(n):
    if n < 2: return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0: return False
    return True

if __name__ == '__main__':
    n, x = map(int, input().split())
    snt, i = 2, 0
    print(x, end = ' ')
    while i < n:
        if nt(snt):
            x += snt
            i += 1
            print(x, end = ' ')
        snt += 1