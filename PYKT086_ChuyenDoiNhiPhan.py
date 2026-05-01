import os

def h10(x):
    val = 0
    for i in range(len(x)):
        val += int(x[-1 - i]) * (2 ** i)
    return val

def h4(x):
    while len(x) % 2 != 0:
        x = '0' + x
    ans = ""
    for i in range(0, len(x), 2):
        ans += str(h10(x[i : i + 2]))
    return ans

def h8(x):
    while len(x) % 3 != 0:
        x = '0' + x
    ans = ""
    for i in range(0, len(x), 3):
        ans += str(h10(x[i : i + 3]))
    return ans

def h16(x):
    while len(x) % 4 != 0:
        x = '0' + x
    ans = ""
    for i in range(0, len(x), 4):
        val = h10(x[i : i + 4])
        if val < 10: ans += str(val)
        else: ans += chr(ord('A') + val - 10)
    return ans

if __name__ == '__main__':
    f = open('DATA.in', 'r')
    t = int(f.readline())
    for _ in range(t):
        b = int(f.readline())
        x = f.readline().strip()
        if b == 2: print(x)
        elif b == 4: print(h4(x))
        elif b == 8: print(h8(x))
        elif b == 16: print(h16(x))