t = int(input())
a = []

for _ in range(t):
    s = input()
    a.append(s)

b = set(a)    
print(len(b))