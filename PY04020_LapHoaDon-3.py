class MatHang:
    def __init__(self, id, name, sl, dongia, chietkhau):
        self.id = id
        self.name = name
        self.sl = sl
        self.dongia = dongia
        self.chietkhau = chietkhau
    
    def tongtien(self):
        tong = self.dongia * self.sl - self.chietkhau
        return tong
    
if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id, name, sl, dongia, chietkhau = input(), input(), int(input()), int(input()), int(input())
        a.append(MatHang(id, name, sl, dongia, chietkhau))
    a.sort(key = lambda x : (-x.tongtien()))
    for x in a: print(x.id, x.name, x.sl, x.dongia, x.chietkhau, x.tongtien())