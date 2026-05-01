from decimal import Decimal, ROUND_HALF_UP

class SinhVien:
    def __init__(self, id, name, mon1, mon2, mon3):
        self.id = id
        self.name = ' '.join(w.capitalize() for w in name.strip().split())
        tong = Decimal(mon1 * 3 + mon2 * 3 + mon3 * 2)
        self.diemtb = (tong / Decimal(8)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def tb(self):
        return self.diemtb
    
if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id = 'SV{:02d}'.format(i + 1)
        name, mon1, mon2, mon3 = input(), int(input()), int(input()), int(input())
        a.append(SinhVien(id, name, mon1, mon2, mon3))
    a.sort(key=lambda x: (-x.tb(), x.id))
    rank = 1
    print(f"{a[0].id} {a[0].name} {a[0].tb()} {rank}")
    for i in range(1, n):
        if a[i].tb() == a[i-1].tb():
            print(f"{a[i].id} {a[i].name} {a[i].tb()} {rank}")
        else:
            rank = i + 1
            print(f"{a[i].id} {a[i].name} {a[i].tb()} {rank}")