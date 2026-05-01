n = 1
while n != 0:
    n = int(input())
    a = []
    for i in range(n):
        x = int(input())
        a.append(x)
    if n != 0 and min(a) != max(a): print(min(a), max(a))
    elif n != 0 and min(a) == max(a): print('BANG NHAU')