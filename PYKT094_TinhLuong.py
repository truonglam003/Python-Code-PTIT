class PhongBan:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class NhanVien:
    def __init__(self, id, name, salary, room, day):
        self.id = id
        self.name = name
        self.salary = salary
        self.room = room
        self.day = day

    def tinhluong(self):
        luong = 0
        if self.id[:1] == 'A':
            if 1 <= int(self.id[1:3]) <= 3: luong = self.salary * 10 * self.day
            elif 4 <= int(self.id[1:3]) <= 8: luong = self.salary * 12 * self.day
            elif 9 <= int(self.id[1:3]) <= 15: luong = self.salary * 14 * self.day
            else: luong = self.salary * 20 * self.day
        elif self.id[:1] == 'B':
            if 1 <= int(self.id[1:3]) <= 3: luong = self.salary * 10 * self.day
            elif 4 <= int(self.id[1:3]) <= 8: luong = self.salary * 11 * self.day
            elif 9 <= int(self.id[1:3]) <= 15: luong = self.salary * 13 * self.day
            else: luong = self.salary * 16 * self.day
        elif self.id[:1] == 'C':
            if 1 <= int(self.id[1:3]) <= 3: luong = self.salary * 9 * self.day
            elif 4 <= int(self.id[1:3]) <= 8: luong = self.salary * 10 * self.day
            elif 9 <= int(self.id[1:3]) <= 15: luong = self.salary * 12 * self.day
            else: luong = self.salary * 14 * self.day
        else:
            if 1 <= int(self.id[1:3]) <= 3: luong = self.salary * 8 * self.day
            elif 4 <= int(self.id[1:3]) <= 8: luong = self.salary * 9 * self.day
            elif 9 <= int(self.id[1:3]) <= 15: luong = self.salary * 11 * self.day
            else: luong = self.salary * 13 * self.day
        return luong

n = int(input())
phong, nv = [], []
for _ in range(n):
    tmp = list(map(str, input().split()))
    id, name = tmp[0], ' '.join(tmp[1:])
    phong.append(PhongBan(id, name))
m = int(input())
for i in range(m):
    id, name = input(), input()
    salary, day, room = int(input()), int(input()), ''
    salary *= 1000
    for x in phong:
        if id[3:] == x.id: room = x.name
    nv.append(NhanVien(id, name, salary, room, day))
for x in nv:
    print(x.id, x.name, x.room, x.tinhluong())