def sinh(a, k, n):
    i = k
    while i > 0 and a[i] == n - k + i: i -= 1
    if i == 0: return False
    else:
        a[i] += 1
        for j in range(i + 1, k + 1): a[j] = a[j - 1] + 1
    return True

if __name__ == '__main__':
    n, k = map(int, input().split())
    tmp = input().split()
    ans = list(set(tmp))
    ans.sort()
    n = len(ans)
    a = [0] + [i for i in range(1, k + 1)]
    ok = True
    while ok:
        for i in range(1, k + 1): print(ans[a[i] - 1], end = ' ')
        print()
        ok = sinh(a, k, n)