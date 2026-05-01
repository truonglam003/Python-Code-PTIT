t = int(input())
for _ in range(t):
    s = input().strip()
    n = input().strip()
    if n == "":
        print(0)
    else:
        print(s.count(n))