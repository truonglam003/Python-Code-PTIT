def check(s):
    if len(s) != 4: return False
    for x in s:
        if not x.isdigit(): return False
        if len(x) > 1 and x[0] == '0': return False
        if not (0 <= int(x) <= 255): return False
    return True 

t = int(input())
for _ in range(t):
    s = input()
    news = s.split('.')
    if check(news): print('YES')
    else: print('NO')