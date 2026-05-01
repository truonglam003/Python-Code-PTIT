import math

class Point:
    def __init__(self, po1, po2):
        self.po1 = po1
        self.po2 = po2

    def distance(self, other):
        d = math.dist([self.po1, self.po2], [other.po1, other.po2])
        return '%.4f' % d
    
def Decimal(n):
    return float(n)

if __name__ == '__main__':
    t = int(input())
    while t > 0:
        arr = input().split()
        p1 = Point(Decimal(arr[0]), Decimal(arr[1]))
        p2 = Point(Decimal(arr[2]), Decimal(arr[3]))
        print(p1.distance(p2))
        t -= 1