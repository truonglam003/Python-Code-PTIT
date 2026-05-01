from datetime import *

class CaThi:
    def __init__(self, id, date, time, room):
        self.id = id
        self.date = date
        self.time = time
        self.room = room

    def reverseDay(self):
        return datetime.strptime(self.date, '%d/%m/%Y')
    def formatTime(self):
        return datetime.strptime(self.time, '%H:%M').time()
    
if __name__ == '__main__':
    f = open('CATHI.in', 'r')
    n = int(f.readline())
    a = []
    for i in range(n):
        id = 'C{:03d}'.format(i + 1)
        date, time, room = f.readline().strip(), f.readline().strip(), int(f.readline().strip())
        a.append(CaThi(id, date, time, room))
    a.sort(key = lambda x : (x.reverseDay(), x.formatTime(), x.id))
    for x in a: print(x.id, x.date, x.time, x.room)