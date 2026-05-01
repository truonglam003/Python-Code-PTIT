from datetime import *

class TayDua:
    def __init__(self, id, name, location, velocity):
        self.id = id
        self.name = name
        self.location = location
        self.velocity = velocity
    
def calcuTime(endin):
    t1 = datetime.strptime("6:00", "%H:%M")
    t2 = datetime.strptime(endin, "%H:%M")
    delta = t2 - t1
    hours = delta.total_seconds() / 3600
    return hours

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        name, location, endin = input().strip(), input().strip(), input()
        id = location[0]
        for j in range(1, len(location) - 1):
            if location[j] == ' ': id += location[j + 1]
        id += name[0]
        for j in range(1, len(name) - 1):
            if name[j] == ' ': id += name[j + 1]
        velocity = 120 / calcuTime(endin)
        a.append(TayDua(id, name, location, velocity))
    a.sort(key = lambda x : (-x.velocity))
    for x in a:
        print(x.id, x.name, x.location, round(x.velocity), 'Km/h')