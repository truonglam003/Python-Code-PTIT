class kh:
    def __init__(self, id, name, start, end):
        self.id = id
        self.name = name
        self.old = old
        self.new = new

    def tong(self):
        so = self.new - self.old
        if so <= 50:
            cost = so * 100
            cost += cost * 2 / 100
        elif so <= 100:
            cost = 50 * 100 + (so - 50) * 150
            cost += cost * 3 / 100
        else:
            cost = 50 * 100 + 50 * 150 + (so - 100) * 200
            cost += cost * 5 / 100
        return round(cost)

n = int(input())
a = []
for i in range(n):
    id = "KH{:02d}".format(i + 1)
    name = input()
    old, new = int(input()), int(input())
    a.append(kh(id, name, old, new))
a.sort(key = lambda x : (-x.tong()))
for i in range(n):
    print(a[i].id, a[i].name, a[i].tong())