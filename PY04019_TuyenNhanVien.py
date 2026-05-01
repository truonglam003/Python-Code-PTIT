class NhanVien:
    def __init__(self, id, name, d1, d2):
        self.id = id
        self.name = name
        if d1 > 10: self.d1 = d1 / 10
        else: self.d1 = d1
        if d2 > 10: self.d2 = d2 / 10
        else: self.d2 = d2
    
    def tb(self):
        return (self.d1 + self.d2) / 2
    
    def rank(self):
        if x.tb() < 5: return 'TRUOT'
        elif x.tb() < 8: return 'CAN NHAC'
        elif x.tb() <= 9.5: return 'DAT'
        else: return 'XUAT SAC'

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id = 'TS0' + str(i + 1)
        name = input()
        d1, d2 = float(input()), float(input())
        a.append(NhanVien(id, name, d1, d2))
    a.sort(key = lambda x : (-x.tb()))
    for x in a:
        print('{} {} {:.2f} {}'.format(x.id, x.name, x.tb(), x.rank()))