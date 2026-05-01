import os
import sys

f = open('DATA.in', 'r')
a, ans = [], []
line = f.readline()
while(line):
    line = line.strip()
    if line: a.append(line)
    line = f.readline()
for x in a:
    k = x.split()
    for y in k:
        if (y.isdigit() and int(y) > sys.maxsize) or not y.isdigit(): ans.append(y)
ans.sort()
for x in ans: print(x, end = ' ')