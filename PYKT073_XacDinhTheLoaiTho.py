n = int(input())
a = [input().strip() for _ in range(n)]
res = []
i = 0
while i < n:
    words = len(a[i].split())
    if words == 7:
        if i + 3 < n and all(len(a[i + j].split()) == 7 for j in range(4)):
            res.append(2)
            i += 4
        else:
            i += 1
    elif words == 6:
        if i + 1 < n and len(a[i + 1].split()) == 8:
            res.append(1)
            i += 2
            while i + 1 < n and len(a[i].split()) == 6 and len(a[i + 1].split()) == 8:
                i += 2
        else:
            i += 1
    else:
        i += 1
print(len(res))
for x in res:
    print(x)