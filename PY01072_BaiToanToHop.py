def sinh(n, k, a):
    i = k
    while i > 0 and a[i] == n - k + i:
        i -= 1
    if i == 0:
        return False
    else:
        a[i] += 1
        for j in range(i + 1, k + 1):
            a[j] = a[j - 1] + 1
    return True

if __name__ == '__main__':
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    ans = sorted(set(a))
    m = len(ans)
    a = [0] + list(range(1, k + 1))
    while True:
        print(*[ans[a[i] - 1] for i in range(1, k + 1)])
        if not sinh(m, k, a):
            break