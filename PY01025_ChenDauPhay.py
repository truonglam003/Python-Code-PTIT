n = input()
ans = []
while len(n) > 3:
    ans.append(n[-3:])
    n = n[:-3]
ans.append(n)
print(','.join(reversed(ans)))

'''if len(n) % 3 == 0:
    for i in range(len(n)):
        print(n[i], end = '')
        if (i + 1) % 3 == 0 and i < len(n) - 1: print(',', end = '')
elif len(n) % 3 == 1:
    print(n[0], end = ',')
    for i in range(1, len(n)):
        print(n[i], end = '')
        if i % 3 == 0 and i < len(n) - 1: print(',', end = '')
else:
    print(n[0 : 2], end = ',')
    for i in range(2, len(n)):
        print(n[i], end = '')
        if (i - 1) % 3 == 0 and i < len(n) - 1: print(',', end = '')'''