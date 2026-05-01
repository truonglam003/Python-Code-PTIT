import sys

a = []
while len(a) < 10:
    a.extend(map(int, input().split()))
print(len(set(x % 42 for x in a)))