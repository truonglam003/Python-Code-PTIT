t = int(input())
for _ in range(t):
    s = input()
    for i in range(0, len(s), 2):
        count = int(s[i + 1])
        while(count > 0):
            print(s[i], end = '')
            count -= 1
    print()