class game:
    def __init__(self, id, name, start, end):
        self.id = id
        self.name = name
        start_tmp = start.split(':')
        end_tmp = end.split(':')
        st = int(start_tmp[0]) * 60 + int(start_tmp[1])
        en = int(end_tmp[0]) * 60 + int(end_tmp[1])
        self.play = en - st

    def toHour(self):
        return str(self.play // 60) + ' gio ' + str(self.play % 60) + ' phut'
    
if __name__ == '__main__':
    n = int(input())
    a = []
    for _ in range(n):
        id, name, start, end = input(), input().strip(), input(), input()
        a.append(game(id, name, start, end))
    a.sort(key = lambda x : (-x.play))
    for x in a:
        print(x.id, x.name, x.toHour())