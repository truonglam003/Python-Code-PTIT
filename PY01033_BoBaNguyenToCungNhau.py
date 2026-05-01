import math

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
    l, r = map(int, input().split())
    arr, ans = [], []
    for i in range(l, r + 1):
        arr.append(i)
    m = len(arr)
    a = [0] + list(range(1, 4))
    while True:
        ans = [arr[a[i] - 1] for i in range(1, 4)]
        if math.gcd(ans[0], ans[1]) == math.gcd(ans[0], ans[2]) == math.gcd(ans[1], ans[2]) == 1:
            print('(', end = '')
            print(ans[0], end = '')
            print(',', ans[1], end = '')
            print(',', ans[2], end = '')
            print(')')
        if not sinh(m, 3, a): break