N = int(input().strip())
digits = ['2', '3', '5', '7']
results = []

def kiemtraduchuso(s):
    for d in digits:
        if d not in s:
            return False
    return True

def backtrack(cur, length):
    if len(cur) == length:
        if kiemtraduchuso(cur) and cur[-1] != '2':
            results.append(int(cur))
        return
    for j in digits:
        backtrack(cur + j, length)

for length in range(4, N + 1):
    backtrack("", length)
results.sort()
for x in results: print(x)