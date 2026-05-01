def notgiam(n):
    for i in range(len(n) - 1):
        if n[i] > n[i + 1]: return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if notgiam(n): print('YES')
        else: print('NO')