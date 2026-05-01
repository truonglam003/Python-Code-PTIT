from collections import *

n, m = map(int, input().split())
a = Counter(list(map(int, input().split())))
ans = []
max1 = max(a.values())
max2 = max((v for v in a.values() if v < max1), default = -1)
for key, val in a.items():
    if val == max2: ans.append(key)
if len(ans) == 0: print("NONE")
else: print(min(ans))