def checkpos(n):
    if len(n) % 2 == 0: return False
    for i in range(0, len(n) - 1, 2):
        if n[i] != n[i + 2]: return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if n[0] != n[1] and checkpos(n): print('YES')
        else: print('NO')