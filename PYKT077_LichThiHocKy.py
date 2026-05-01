from datetime import *

class MonThi:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class LichThi:
    def __init__(self, id, subid, name, day, time, group):
        self.id = id
        self.subid = subid
        self.name = name
        self.day = day
        self.time = time
        self.group = group

    def formatTime(self):
        return datetime.strptime(self.day, "%d/%m/%Y")

n, m = map(int, input().split())
sub = []
for i in range(n):
    id, name = input(), input()
    sub.append(MonThi(id, name))
lich = []
for i in range(m):
    id = 'T{:03d}'.format(i + 1)
    subid, day, time, group = map(str, input().split())
    name = ''
    for x in sub:
        if subid == x.id: name = x.name
    lich.append(LichThi(id, subid, name, day, time, group))
lich.sort(key = lambda x : (x.formatTime(), x.time))
for x in lich:
    print(x.id, x.subid, x.name, x.day, x.time, x.group)