from math import *

class Phi:
    def __init__(self, id, name, oldi, newi):
        self.id = id
        self.name = name
        self.oldi = oldi
        self.newi = newi

    def tong(self):
        chiso = self.newi - self.oldi
        cost = 0
        if chiso <= 50:
            cost = chiso * 100
            cost += cost * 2 / 100
        elif chiso <= 100:
            cost = 50 * 100 + (chiso - 50) * 150
            cost += cost * 3 / 100
        else:
            cost = 50 * 100 + 50 * 150 + (chiso - 100) * 200
            cost += cost * 5 / 100
        return cost
    
s1, s2 = set(input().lower().split()), set(input().lower().split())
ans1 = list(s1.union(s2))
ans1.sort()
for x in ans1: print(x, end = " ")
print()
ans2 = list(s1.intersection(s2))
ans2.sort()
for x in ans2: print(x, end = " ")

'''
Lap trinh huong doi tuong
Ngon ngu lap trinh C++
'''