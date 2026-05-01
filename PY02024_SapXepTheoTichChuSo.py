import functools

def tichcs(n):
    tich = 1
    while n != 0:
        tich *= n % 10
        n //= 10
    return tich

def cmp(a, b):
    tich1, tich2 = tichcs(a), tichcs(b)
    if tich1 == tich2:
        return a - b
    else:
        return tich1 - tich2

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = list(map(int, input().split()))
        a.sort(key = functools.cmp_to_key(cmp))
        for x in a: print(x, end = ' ')
        print()