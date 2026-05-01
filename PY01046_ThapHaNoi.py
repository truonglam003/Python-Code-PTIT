def hanoitower(n, a, b, c):
    if n == 1: print(a, '->', c)
    else:
        hanoitower(n - 1, a, c, b)
        print(a, '->', c)
        hanoitower(n - 1, b, a, c)

if __name__ == '__main__':
    a, b, c = 'A', 'B', 'C'
    n = int(input())
    hanoitower(n, a, b, c)