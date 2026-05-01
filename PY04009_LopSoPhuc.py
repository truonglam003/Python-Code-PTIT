class soPhuc:
    def __init__(self, thuc1, ao1, thuc2, ao2):
        self.sp1 = complex(thuc1, ao1)
        self.sp2 = complex(thuc2, ao2)

    def tinh(self):
        c = (self.sp1 + self.sp2) * self.sp1
        d = (self.sp1 + self.sp2) * (self.sp1 + self.sp2)
        return c, d
    
def format_cpx(k):
    if k.imag < 0: return '{} - {}i'.format(int(k.real), int(-k.imag))
    else: return '{} + {}i'.format(int(k.real), int(k.imag))

if __name__ == '__main__':
    n = int(input())
    a = []
    for _ in range(n):
        x, y, z, t = map(int, input().split())
        a.append(soPhuc(x, y, z, t))
    for x in a:
        c, d = x.tinh()
        print('{}, {}'.format(format_cpx(c), format_cpx(d)))