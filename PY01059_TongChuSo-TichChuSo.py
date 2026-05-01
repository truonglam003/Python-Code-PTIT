t = int(input())
for _ in range(t):
    n = list(map(int, input()))
    tong, tich, check0 = 0, 1, 0
    for i in range(len(n)):
        if i % 2 == 0: tong += n[i]
        else:
            if n[i] != 0: tich *= n[i]
            check0 += n[i]
    print(tong, end = ' ')
    if check0 == 0: print(0)
    else: print(tich)