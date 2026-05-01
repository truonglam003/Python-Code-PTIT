n = input()
so4, so7 = 0, 0
for x in n:
    if x == '4': so4 += 1
    elif x == '7': so7 += 1
if so4 + so7 == 4 or so4 + so7 == 7: print('YES')
else: print('NO')