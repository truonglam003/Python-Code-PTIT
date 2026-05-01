def check(n):
    for x in n:
        if x not in '012': return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if check(n): print('YES')
        else: print('NO')