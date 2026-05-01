from decimal import Decimal, ROUND_HALF_UP, getcontext
getcontext().prec = 28

def read_non_empty():
    while True:
        s = input().strip()
        if s: return s

class HocSinh:
    def __init__(self, id_, name, scores):
        self.id = id_
        self.name = name
        (self.toan, self.van, self.anh, self.li, self.hoa, self.sinh, self.su, self.dia, self.gdcd, self.cn) = scores

    def tb_raw(self) -> Decimal:
        s = self.toan * 2 + self.van * 2 + self.anh + self.li + self.hoa + self.sinh + self.su + self.dia + self.gdcd + self.cn
        return s / Decimal('12')

    def tb_round(self) -> Decimal:
        return self.tb_raw().quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

    def xeploai(self) -> str:
        t = self.tb_round()
        if t >= Decimal('9.0'): return 'XUAT SAC'
        if t >= Decimal('8.0'): return 'GIOI'
        if t >= Decimal('7.0'): return 'KHA'
        if t >= Decimal('5.0'): return 'TB'
        return 'YEU'

if __name__ == '__main__':
    n = int(read_non_empty())
    hs = []
    for i in range(1, n + 1):
        id_ = f'HS{i:02d}'
        name = read_non_empty()
        scores = list(map(Decimal, read_non_empty().split()))
        hs.append(HocSinh(id_, name, scores))
    hs.sort(key=lambda x: (-x.tb_raw(), x.id))

    for s in hs:
        tb = s.tb_round()
        print(f"{s.id} {s.name} {tb:.1f} {s.xeploai()}")

'''
from functools import *

class diem:
    def __init__(self, id, name, toan, van, anh, li, hoa, sinh, su, dia, gdcd, cn):
        self.id = id
        self.name = name
        self.toan = toan
        self.van = van
        self.anh = anh
        self.li = li
        self.hoa = hoa
        self.sinh = sinh
        self.su = su
        self.dia = dia
        self.gdcd = gdcd
        self.cn = cn

    def tb(self):
        tongdiem = (self.toan * 2 + self.van * 2 + self.anh + self.li + self.hoa + self.sinh + self.su + self.dia + self.gdcd + self.cn) / 12
        return round(tongdiem, 1)
    
def cmp(a, b):
    if a.tb() > b.tb(): return -1
    elif a.tb() < b.tb(): return 1
    else:
        if a.name < b.name: return -1
        elif a.name > b.name: return 1
        else: return 0

if __name__ == '__main__':
    n = int(input())
    ans = []
    for idx in range(n):
        if idx + 1 < 10: id = 'HS0' + str(idx + 1)
        else: id = 'HS' + str(idx + 1)
        name = input()
        toan, van, anh, li, hoa, sinh, su, dia, gdcd, cn = map(float, input().split())
        ans.append(diem(id, name, toan, van, anh, li, hoa, sinh, su, dia, gdcd, cn))
    ans.sort(key = cmp_to_key(cmp))
    for i in range(n):
        if ans[i].tb() >= 9.0: print('{} {} {} {}'.format(ans[i].id, ans[i].name, ans[i].tb(), 'XUAT SAC'))
        elif ans[i].tb() >= 8.0: print('{} {} {} {}'.format(ans[i].id, ans[i].name, ans[i].tb(), 'GIOI'))
        elif ans[i].tb() >= 7.0: print('{} {} {} {}'.format(ans[i].id, ans[i].name, ans[i].tb(), 'KHA'))
        elif ans[i].tb() >= 5.0: print('{} {} {} {}'.format(ans[i].id, ans[i].name, ans[i].tb(), 'TB'))
        else: print('{} {} {} {}'.format(ans[i].id, ans[i].name, ans[i].tb, 'YEU'))


3
Luu Thuy Nhi
9.3  9.0  7.1  6.5  6.2  6.0  8.2  6.7  4.8  5.5
Le Van Tam
8.0  8.0  5.5  9.0  6.8  9.0  7.2  8.3  7.2  6.8
Nguyen Thai Binh
9.0  6.4  6.0  7.5  6.7  5.5  5.0  6.0  6.0  6.0
'''