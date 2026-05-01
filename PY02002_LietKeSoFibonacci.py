f = []

def fibo():
    f1 = 1
    f2 = 1
    f.append(f2)
    f.append(f1)
    for i in range(3, 93):
        ans = f1 + f2
        f.append(ans)
        f2 = f1
        f1 = ans

if __name__ == '__main__':
    fibo()
    t = int(input())
    for _ in range(t):
        a, b = map(int, input().split())
        for i in range(a - 1, b): print(f[i], end = ' ')
        print()