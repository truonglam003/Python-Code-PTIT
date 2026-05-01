from functools import *

class student:
    def __init__(self, name, point, sub):
        self.name = name
        self.point = point
        self.sub = sub
    
    def show(self):
        print('{} {} {}'.format(self.name, self.point, self.sub))

def cmp(a, b):
    if a.point != b.point: return b.point - a.point
    if a.sub != b.sub: return a.sub - b.sub
    if a.name != b.name: return a.name < b.name
    return 0

if __name__ == '__main__':
    n = int(input())
    p = []
    for i in range(n):
        name_in = input()
        point_in, sub_in = map(int, input().split())
        p.append(student(name_in, point_in, sub_in))
    p.sort(key = cmp_to_key(cmp))
    for x in p: x.show()