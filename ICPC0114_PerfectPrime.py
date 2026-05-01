from math import *

def sieve(limit):
    prime = bytearray(b"\x01") * (limit + 1)  # mảng bit: 1 = nguyên tố
    prime[0] = prime[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if prime[i]:
            prime[i*i : limit+1 : i] = b"\x00" * (((limit - i*i)//i) + 1)
    return prime

def dx(n):
    return int(str(n)[::-1])

def tongcs(n):
    return sum(int(ch) for ch in str(n))

def checkcs(n, prime):
    while n > 0:
        if not prime[n % 10]:
            return False
        n //= 10
    return True

if __name__ == '__main__':
    t = int(input())
    nums = [int(input()) for _ in range(t)]
    max_n = max(nums)
    limit = max(max_n, max(dx(x) for x in nums), max(tongcs(x) for x in nums))
    prime = sieve(limit)

    for n in nums:
        if prime[n] and prime[dx(n)] and prime[tongcs(n)] and checkcs(n, prime):
            print("Yes")
        else:
            print("No")

'''
prime = [True] * (10 ** 7 + 1)

def dx(n):
    return int(str(n)[::-1])

def sieve():
    prime[0], prime[1] = False, False
    for i in range(2, isqrt(10 ** 7) + 1):
        if prime[i]:
            for j in range(i * i, 10 ** 7 + 1, i):
                prime[j] = False

def tongcs(n):
    return sum(int(x) for x in str(n))

def checkcs(n):
    while n > 0:
        if not prime[n % 10]: return False
        n //= 10
    return True

if __name__ == '__main__':
    sieve()
    t = int(input())
    for _ in range(t):
        n = int(input())
        if prime[n] and prime[dx(n)] and prime[tongcs(n)] and checkcs(n): print("Yes")
        else: print("No")

def dx(n):
    return int(str(n)[::-1])

def checknt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

def tongcs(n):
    return sum(int(x) for x in str(n))

def checkcs(n):
    while n > 0:
        if not checknt(n % 10): return False
        n //= 10
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = int(input())
        if checknt(n) and checknt(dx(n)) and checknt(tongcs(n)) and checkcs(n): print("Yes")
        else: print("No")
'''