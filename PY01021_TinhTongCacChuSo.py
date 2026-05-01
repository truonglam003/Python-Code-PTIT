t = int(input())
for _ in range(t):
    s, xau, num = input(), [], []
    for x in s:
        if x.isdigit(): num.append(int(x))
        else: xau.append(x)
    xau.sort()
    for x in xau: print(x, end = '')
    print(str(sum(num)))