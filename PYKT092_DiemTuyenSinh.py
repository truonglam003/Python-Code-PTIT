class TuyenSinh:
    def __init__(self, id, name, grade, region, locate):
        self.id = id
        self.name = name
        self.grade = grade
        self.region = region
        self.locate = locate

    def uutien(self):
        point = self.grade
        if self.locate == 1: point += 1.5
        elif self.locate == 2: point += 1
        if self.region != 'Kinh': point += 1.5
        return point
    
    def xettuyen(self):
        if self.uutien() >= 20.5: return 'Do'
        else: return 'Truot'

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id = 'TS{:02d}'.format(i + 1)
        name, grade, region, locate = input(), float(input()), input(), int(input())
        name = name.title()
        name = ' '.join(name.split())
        a.append(TuyenSinh(id, name, grade, region, locate))
    a.sort(key = lambda x : (-x.uutien(), x.id))
    for x in a: print('{} {} {:.1f} {}'.format(x.id, x.name, x.uutien(), x.xettuyen()))