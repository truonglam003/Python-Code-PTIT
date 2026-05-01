import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        x0 = self.x - other.x
        y0 = self.y - other.y
        return math.sqrt(x0 * x0 + y0 * y0)
    
class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        ab = self.a.distance(self.b)
        bc = self.b.distance(self.c)
        ac = self.c.distance(self.a)
        if max(ab, bc, ac) * 2 >= ab + bc + ac: print('INVALID')
        else:
            area_n = math.sqrt((ab + bc + ac) * (ab + bc - ac) * (ab - bc + ac) * (-ab + bc + ac)) / 4
            print("%.2f" % area_n)

a = []
t = int(input())
for x in range(t):
    a += [float(i) for i in input().split()]
i = 0
for index in range(t):
    tri = Triangle(Point(a[i], a[i+1]), Point(a[i+2], a[i+3]), Point(a[i+4], a[i+5]))
    tri.area()
    i += 6