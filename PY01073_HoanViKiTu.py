import itertools
 
a = input()
ans = itertools.permutations(a)
for i in ans:
    for x in i: print(x, end = '')
    print()

'''
from itertools import *

def Permutation(string):
    permut = permutations(string)
    result = [''.join(p) for p in permut]
    return result

if __name__ == '__main__':
    s = input()
    ans = Permutation(s)
    for x in ans: print(x)
'''