import math

class phanso:
    def __init__(self, tu, mau):
        self.tu = tu
        self.mau = mau

    def toigian(self):
        uoc = math.gcd(self.tu, self.mau)
        self.tu //= uoc
        self.mau //= uoc

    def tongps(self, other):
        tu = self.tu * other.mau + other.tu * self.mau
        mau = self.mau * other.mau
        res = phanso(tu, mau)
        res.toigian()
        return res

tu1, mau1, tu2, mau2 = map(int, input().split())
ps1 = phanso(tu1, mau1)
ps2 = phanso(tu2, mau2)
res = ps1.tongps(ps2)
print('{}/{}'.format(res.tu, res.mau))