s1, s2 = input(), input()
s1 = s1.lower().split()
s2 = s2.lower().split()
u = list(set(s1).union(set(s2)))
u.sort()

i = list(set(s1).intersection(set(s2)))
i.sort()

for x in u: print(x, end = ' ')
print()
for x in i: print(x, end = ' ')