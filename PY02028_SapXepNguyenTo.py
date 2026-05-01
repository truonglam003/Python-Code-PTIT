from math import *

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0: return False
    return True

def selectionSort(a, n):
    min_dex = 0
    for i in range(n):
        if nt(a[i]): 
            min_dex = i
            for j in range(i + 1, n):
                if a[j] < a[min_dex] and nt(a[j]): min_dex = j
            a[i], a[min_dex] = a[min_dex], a[i]

if __name__ == '__main__':
    n = int(input())
    a = list(map(int, input().split()))
    selectionSort(a, n)
    for x in a: print(x, end = ' ')