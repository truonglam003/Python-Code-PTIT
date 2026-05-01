n = int(input())
a, tmp, cnt = [], [], 0
for i in range(n):
    s = input()
    a.append(s)
for x in a:
    if x == '':
        print(tmp[0] + ': ' + str(cnt - 1))
        tmp.clear()
        cnt = 0
    else:
        cnt += 1
        tmp.append(x)
if len(tmp) != 0:
    print(tmp[0] + ': ' + str(cnt - 1))