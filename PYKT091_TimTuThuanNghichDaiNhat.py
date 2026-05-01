from collections import *

def tn(n):
    return n == n[::-1]

f = open('VANBAN.in', 'r')
a = f.read().split()
b = Counter(a)
length = 0
for key in b:
    if tn(key): length = max(length, len(key))
ans = set()
for word in a:
    if word not in ans and tn(word) and len(word) == length:
        print(word, b[word])
        ans.add(word)