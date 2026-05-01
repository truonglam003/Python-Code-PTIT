class SinhVien:
    def __init__(self, id, name, classname, cc, diemcc):
        self.id = id
        self.name = name
        self.classname = classname
        self.cc = cc
        self.diemcc = diemcc
    
    def tinhcc(self):
        for i in self.cc:
            if i == 'v': self.diemcc -= 2
            elif i == 'm': self.diemcc -= 1
    
    def show(self):
        if self.diemcc > 0: print(self.id, self.name, self.classname, self.diemcc)
        else: print(self.id, self.name, self.classname, 0, 'KDDK')
    
if __name__ == '__main__':
    n = int(input())
    a = []
    for _ in range(n):
        id, name, classname = input(), input(), input()
        a.append(SinhVien(id, name, classname, '', 10))
    for _ in range(n):
        x, y = input().split()
        for sv in a:
            if sv.id == x:
                sv.cc = y
                break
    for i in range(n):
        a[i].tinhcc()
        a[i].show()