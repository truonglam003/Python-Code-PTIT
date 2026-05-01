def incre(n, idx):
    if len(n) < 3: return False
    for i in range(idx):
        if n[i] >= n[i + 1]: return False
    return True

def decre(n, idx):
    if len(n) < 3: return False
    for i in range(idx, len(n) - 1):
        if n[i] <= n[i + 1]: return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = list(map(int, input()))
        if incre(n, n.index(max(n))) and decre(n, n.index(max(n))): print('YES')
        else: print('NO')