s, a, n = input(), [], 0
if len(s) % 2 == 0: n = len(s)
else: n = len(s) - 1
for i in range(0, n, 2):
    tmp = s[i] + s[i + 1]
    num = int(tmp)
    a.append(num)
ans = []
for x in a:
    if x not in ans: ans.append(x)
for x in ans: print(x, end = ' ')