from math import *

class phanSo:
    def __init__(self, tu, mau):
        self.tu = tu
        self.mau = mau

    def toigian(self):
        uoc = gcd(self.tu, self.mau)
        self.tu //= uoc
        self.mau //= uoc

tu, mau = map(int, input().split())
p = phanSo(tu, mau)
p.toigian()
print('{}/{}'.format(p.tu, p.mau))