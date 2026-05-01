t = int(input())
for _ in range(t):
    n, cnt = int(input()), 0
    tong = n
    while(tong % 7 != 0 and cnt <= 1000):
        tong = n + int(str(n)[::-1])
        n = tong
        cnt += 1
    print(tong)