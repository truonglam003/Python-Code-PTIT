class Rectangle:
    def __init__(self, dai, rong, colour):
        self.dai = dai
        self.rong = rong
        self.colour = colour

    def perimeter(self):
        return (self.dai + self.rong) << 1
    
    def area(self):
        return self.dai * self.rong
    
    def color(self):
        return self.colour.title()
    
arr = input().split()
if int(arr[0]) > 0 and int(arr[1]) > 0:
    r = Rectangle(int(arr[0]), int(arr[1]), str(arr[2]))
    print('{} {} {}'.format(r.perimeter(), r.area(), r.color()))
else:
    print('INVALID')