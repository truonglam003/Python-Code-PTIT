from datetime import *

class KhachHang:
    def __init__(self, id, name, room, roomst, roomend, service):
        self.id = id
        self.name = name
        self.room = room
        st = roomst.split('/')
        ed = roomend.split('/')
        day = datetime(int(ed[2]), int(ed[1]), int(ed[0])) - datetime(int(st[2]), int(st[1]), int(st[0]))
        self.days = day.days + 1
        self.service = service

    def tongtien(self):
        if self.room // 100 == 1: return 25 * self.days + self.service
        elif self.room // 100 == 2: return 34 * self.days + self.service
        elif self.room // 100 == 3: return 50 * self.days + self.service
        elif self.room // 100 == 4: return 80 * self.days + self.service

    def show(self):
        print(self.id, self.name, self.room, self.days, self.tongtien())

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id = "KH{:02d}".format(i + 1)
        name, room, start, end, service = input(), int(input()), input(), input(), int(input())
        a.append(KhachHang(id, name, room, start, end, service))
    a.sort(key = lambda x : (-x.tongtien()))
    for i in range(n): a[i].show()