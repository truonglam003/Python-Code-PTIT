class sinhVien:
    def __init__(self, name, birth, m1, m2, m3):
        self.name = name
        self.birth = birth
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def show(self):
        print('{} {} {}'.format(self.name, self.birth, self.m1 + self.m2 + self.m3))

if __name__ == '__main__':
    name, birth, m1, m2, m3 = input(), input(), float(input()), float(input()), float(input())
    p = sinhVien(name, birth, m1, m2, m3)
    p.show()