class GiaoVien:
    def __init__(self, id, name, mxt, tin, chuyen):
        self.id = id
        self.name = name
        self.mxt = mxt
        diem = tin * 2 + chuyen
        self.diem = diem

    def tong(self):
        diem = self.diem
        if self.mxt[1] == '1': diem += 2.0
        elif self.mxt[1] == '2': diem += 1.5
        elif self.mxt[1] == '3': diem += 1.0
        return diem

    def monhoc(self):
        if self.mxt[0] == 'A': return 'TOAN'
        elif self.mxt[0] == 'B': return 'LY'
        elif self.mxt[0] == 'C': return 'HOA'

    def xeploai(self):
        if self.tong() >= 18.0: return 'TRUNG TUYEN'
        else: return 'LOAI'

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id = 'GV{:02d}'.format(i + 1)
        name, mxt, tin, chuyen = input(), input().strip(), float(input()), float(input())
        a.append(GiaoVien(id, name, mxt, tin, chuyen))
    a.sort(key = lambda x : (-x.tong()))
    for x in a: print("{} {} {} {:.1f} {}".format(x.id, x.name, x.monhoc(), x.tong(), x.xeploai()))