t = int(input())
while t > 0:
    s = input()
    tmp = ""
    for x in s:
        if x.isdigit(): tmp += x
        else: tmp += " "
    a = tmp.split()
    print(max(map(int, a)))
    t -= 1