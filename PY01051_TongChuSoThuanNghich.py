t = int(input())
for _ in range(t):
    n = input()
    sum_n = sum(int(x) for x in n)
    if len(str(sum_n)) > 1 and str(sum_n) == str(sum_n)[::-1]: print('YES')
    else: print('NO')