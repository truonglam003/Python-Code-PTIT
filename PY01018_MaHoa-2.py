p = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_."

while True:
    line = input().strip()
    if line == "0": break
    k, s = line.split()
    k = int(k)
    ans = ""
    for i in range(len(s)):
        idx = p.index(s[i])
        ans += p[(idx + k) % 28]
    print(ans[::-1])