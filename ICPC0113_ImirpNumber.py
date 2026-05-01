from math import *
prime = [True] * (10 ** 6 + 1)

def dx(n):
    n = str(n)
    n = n[::-1]
    return int(n)

def sieve():
    prime[0], prime[1] = False, False
    for i in range(2, isqrt(10 ** 6) + 1):
        if prime[i]:
            for j in range(i * i, 10 ** 6 + 1, i):
                prime[j] = False

if __name__ == '__main__':
    sieve()
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = []
        for i in range(13, n):
            if prime[i] and prime[dx(i)] and dx(i) < n and i != dx(i):
                if dx(i) not in a:
                    a.append(i)
                    a.append(dx(i))
        for x in a: print(x, end = " ")
        print()