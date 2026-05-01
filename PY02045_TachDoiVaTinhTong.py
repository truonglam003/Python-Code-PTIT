s = input()
while len(s) > 1:
    n = len(s) // 2
    l = s[:n]
    r = s[n:]
    if l == '': l = '0'
    ans = int(l) + int(r)
    print(ans)
    s = str(ans)