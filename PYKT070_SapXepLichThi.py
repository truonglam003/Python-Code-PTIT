from datetime import *

class MonThi:
    def __init__(self, id, name, type):
        self.id = id
        self.name = name
        self.type = type

class CaThi:
    def __init__(self, id, date, time, room):
        self.id = id
        self.date = date
        self.time = time
        self.room = room

class LichThi:
    def __init__(self, date, time, room, name, group, stunum):
        self.date = date
        self.time = time 
        self.room = room
        self.name = name
        self.group = group
        self.stunum = stunum

    def formatDate(self):
        return datetime.strptime(self.date, '%d/%m/%Y')

f1 = open('MONTHI.in', 'r')
f2 = open('CATHI.in', 'r')
f3 = open('LICHTHI.in', 'r')
n, m, p = int(f1.readline()), int(f2.readline()), int(f3.readline())
mon, ca, lich = [], [], []
for i in range(n):
    id, name, type = f1.readline().strip(), f1.readline().strip(), f1.readline().strip()
    mon.append(MonThi(id, name, type))
for i in range(m):
    id = 'C{:03d}'.format(i + 1)
    date, time, room = f2.readline().strip(), f2.readline().strip(), f2.readline().strip()
    ca.append(CaThi(id, date, time, room))
for i in range(p):
    strn = f3.readline().strip()
    id, subid, lobby, stu = strn.split()
    for x in ca:
        if id == x.id:
            date = x.date
            time = x.time
            room = x.room
    for x in mon:
        if subid == x.id: name = x.name
    lich.append(LichThi(date, time, room, name, lobby, stu))
lich.sort(key = lambda x : (x.formatDate(), x.time))
for x in lich:
    print(x.date, x.time, x.room, x.name, x.group, x.stunum)