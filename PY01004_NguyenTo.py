import math

prime = [True] * (10 ** 6 + 1)

def sieve():
    prime[0], prime[1] = False, False
    for i in range(2, math.isqrt(10 ** 6) + 1):
        if prime[i]:
            for j in range(i * i, math.isqrt(10 ** 6) + 1):
                prime[j] = False

if __name__ == '__main__':
    sieve()
    t = int(input())
    for _ in range(t):
        n, cnt = int(input()), 0
        for i in range(1, n):
            if math.gcd(i, n) == 1: cnt += 1
        if prime[cnt]: print('YES')
        else: print('NO')