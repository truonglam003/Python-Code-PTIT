import os

f = open('CONTACT.in', 'r')
a = []
line = f.readline()
while line:
    line = line.strip()
    print(line)
    if line: a.append(line.lower())
    line = f.readline()
b = set(a)
for x in sorted(b): print(x)