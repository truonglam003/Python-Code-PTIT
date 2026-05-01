from math import *
prime = [True] * (10 ** 6 + 1)

def sieve():
    prime[0], prime[1] = False, False
    for i in range(2, isqrt(10 ** 6) + 1):
        if prime[i]:
            for j in range(i * i, 10 ** 6 + 1, i):
                prime[j] = False

def check(a, n):
    while len(a) <= 3 and a[len(a) - 1] < n:
        if prime[i]:
            a.append(i)
        i += 1

    if((a[1] == a[0] + 2 and a[2] == a[0] + 6) or (a[1] == a[0] + 4 and a[2] == a[0] + 6)): return True
    else: return False

if __name__ == '__main__':
    sieve()
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = []
        cnt = 0
        check(a, n)
        if check(a): cnt += 1