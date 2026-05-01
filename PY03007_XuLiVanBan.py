import re
import sys

vb, slen = [], ''
tmp = sys.stdin.read()
for x in tmp:
    if x in '.?!': 
        word = ' '.join(slen.split())
        if re.search(r'[A-Za-z0-9]', word):
            word = word.lower().capitalize()
            vb.append(word)
        slen = ''
    else:
        slen += x 
for x in vb: print(x)