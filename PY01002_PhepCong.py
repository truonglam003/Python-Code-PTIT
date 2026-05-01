s = input()
a = []
for x in s:
    if x.isdigit(): a.append(x)
if int(a[0]) + int(a[1]) == int(a[2]): print('YES')
else: print('NO')