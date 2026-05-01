while True:
    x, y, z, t = map(int, input().split())
    if [x, y, z, t] == [0, 0, 0, 0]:
        break
    cnt = 0
    while not (x == y == z == t):
        x0, y0, z0, t0 = x, y, z, t
        x = abs(x0 - y0)
        y = abs(y0 - z0)
        z = abs(z0 - t0)
        t = abs(t0 - x0)
        cnt += 1
    print(cnt)