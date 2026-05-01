class Matrix:
    def __init__(self, n, m, data=None):
        self.n = n
        self.m = m
        if data is None:
            self.a = [[0] * m for _ in range(n)]
        else:
            self.a = data

    @classmethod
    def read(cls, n, m):
        data = []
        got = 0
        while got < n:
            parts = input().strip().split()
            if not parts:
                continue
            row = list(map(int, parts))
            data.append(row)
            got += 1
        return cls(n, m, data)

    def transpose(self):
        tdata = [[self.a[i][j] for i in range(self.n)] for j in range(self.m)]
        return Matrix(self.m, self.n, tdata)

    def multiply_with_transpose(self):
        res = [[0] * self.n for _ in range(self.n)]
        for i in range(self.n):
            for j in range(self.n):
                s = 0
                for k in range(self.m):
                    s += self.a[i][k] * self.a[j][k]
                res[i][j] = s
        return Matrix(self.n, self.n, res)

    def print_matrix(self):
        for row in self.a:
            print(*row)

t = int(input().strip())
for _ in range(t):
    while True:
        line = input().strip()
        if line:
            n, m = map(int, line.split())
            break
    mat = Matrix.read(n, m)
    prod = mat.multiply_with_transpose()
    prod.print_matrix()