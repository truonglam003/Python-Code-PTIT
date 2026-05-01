t = int(input())
for _ in range(t):
    n = input()
    ans = 1
    for x in n:
        if x != '0': ans *= int(x)
    print(ans)