t = int(input())
for _ in range(t):
    [p, q] = input().split()
    x = input().split()
    if p > q: p, q = q, p
    if(len(x) > 1):
        x1_in, x2_in = x[0], x[1]
    else:
        x1_in = x[0]
        x2_in = input()

    i = 0
    x1_min = ''
    x2_min = ''
    
    x1_max = ''
    x2_max = ''
    
    for i in range(len(x1_in)):
        if x1_in[i] == q: x1_min += p 
        else: x1_min += x1_in[i]

    for i in range(len(x2_in)):
        if x2_in[i] == q: x2_min += p
        else: x2_min += x2_in[i]

    for i in range(len(x1_in)):
        if x1_in[i] == p: x1_max += q
        else: x1_max += x1_in[i]

    for i in range(len(x2_in)):
        if x2_in[i] == p: x2_max += q
        else: x2_max += x2_in[i]

    print(int(x1_min) + int(x2_min), int(x1_max) + int(x2_max))