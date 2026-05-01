import itertools

t = int(input())
for _ in range(t):
    n = int(input())
    a = [str(i) for i in range(1, n + 1)]
    ans = list(itertools.permutations(a))
    print(len(ans))
    for x in reversed(ans):
        print(''.join(x), end=' ')
    print()