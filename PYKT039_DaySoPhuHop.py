t = int(input())

for _ in range(t):
    n = int(input())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    A.sort()
    B.sort()

    ok = all(a <= b for a, b in zip(A, B))
    print("YES" if ok else "NO")