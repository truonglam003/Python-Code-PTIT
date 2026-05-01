n = 1e9
while n != 0:
    n, cnt = int(input()), 1
    if n == 0: break
    elif n == 1:
        print(1)
        continue
    else:
        while n > 1:
            if n % 2 == 0:
                n //= 2
            else:
                n = n * 3 + 1
            cnt += 1
    print(cnt)