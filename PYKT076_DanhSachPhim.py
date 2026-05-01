from datetime import *

class RoPhim:
    def __init__(self, id, typeid, date, name, episode):
        self.id = id
        self.typeid = typeid
        self.date = date
        self.name = name
        self.episode = episode

    def times(self):
        return datetime.strptime(self.date, '%d/%m/%Y')

if __name__ == '__main__':
    n, m = map(int, input().split())
    a, type = [], []
    for i in range(n): type.append(input())
    for i in range(m):
        id = 'P{:03d}'.format(i + 1)
        typeid, date, name, episode = input(), input(), input(), int(input())
        a.append(RoPhim(id, typeid, date, name, episode))
    a.sort(key = lambda x : (x.times(), x.name, -x.episode))
    for x in a:
        print(x.id, type[int(x.typeid[2:]) - 1], x.date, x.name, x.episode)