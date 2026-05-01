from math import *

def tongcs(n):
    return sum(int(ch) for ch in n)

def near2(n):
    for i in range(len(n) - 1):
        if abs(int(n[i]) - int(n[i + 1])) != 2: return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if tongcs(n) % 10 == 0 and near2(n): print('YES')
        else: print('NO')