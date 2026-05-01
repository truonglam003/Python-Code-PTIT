t = int(input())
for _ in range(t):
    s = input().strip()
    ans = ""
    cnt = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            cnt += 1
        else:
            ans += str(cnt) + s[i-1]
            cnt = 1
    ans += str(cnt) + s[-1]
    print(ans)