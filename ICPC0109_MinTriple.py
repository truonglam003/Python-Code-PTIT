t = int(input())
for _ in range(t):
    n = int(input())
    a, b = list(map(int, input().split())), []
    for i in range(3):
        b.append(min(a))
        a.remove(min(a))
    print(sum(b))