def sinh_tn_chan():
    a = []
    digits = ['0', '2', '4', '6', '8']
    for x in digits[1:]:
        a.append(int(x + x))
    for x in digits[1:]:
        for y in digits:
            a.append(int(x + y + y + x))
    for x in digits[1:]:
        for y in digits:
            for z in digits:
                a.append(int(x + y + z + z + y + x))
    return sorted(a)

palins = sinh_tn_chan()

t = int(input())
for _ in range(t):
    n = int(input())
    res = [str(x) for x in palins if x < n]
    print(' '.join(res))