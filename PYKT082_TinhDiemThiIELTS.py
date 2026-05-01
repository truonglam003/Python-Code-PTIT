def convert(n):
    if 3 <= n <= 4: return 2.5
    elif 5 <= n <= 6: return 3.0
    elif 7 <= n <= 9: return 3.5
    elif 10 <= n <= 12: return 4.0
    elif 13 <= n <= 15: return 4.5
    elif 16 <= n <= 19: return 5.0
    elif 20 <= n <= 22: return 5.5
    elif 23 <= n <= 26: return 6.0
    elif 27 <= n <= 29: return 6.5
    elif 30 <= n <= 32: return 7.0
    elif 33 <= n <= 34: return 7.5
    elif 35 <= n <= 36: return 8.0
    elif 37 <= n <= 38: return 8.5
    else: return 9.0

def roundn(n):
    if n - float(int(n)) < 0.25: return float(int(n))
    elif n - float(int(n)) < 0.75: return float(int(n)) + 0.5
    else: return float(int(n)) + 1.0

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        x, y, z, t = map(float, input().split())
        xnew, ynew = convert(int(x)), convert(int(y))
        result = (xnew + ynew + z + t) / 4
        print(roundn(result))