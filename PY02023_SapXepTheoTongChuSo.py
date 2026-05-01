import functools

def tongcs(n):
    tong = 0
    while n != 0:
        tong += n % 10
        n //= 10
    return tong

def cmp(a, b):
    tong1, tong2 = tongcs(a), tongcs(b)
    if tong1 == tong2:
        return a - b
    else:
        return tong1 - tong2

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = list(map(int, input().split()))
        a.sort(key = functools.cmp_to_key(cmp))
        for x in a: print(x, end = ' ')
        print()