class Thi:
    def __init__(self, id, name, form):
        self.id = id
        self.name = name
        self.form = form

if __name__ == '__main__':
    n = int(input())
    a = []
    for i in range(n):
        id, name, form = input(), input(), input()
        a.append(Thi(id, name, form))
    a.sort(key = lambda x : x.id)
    for x in a: print(x.id, x.name, x.form)