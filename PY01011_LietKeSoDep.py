def thuannghich(n):
    n = str(n)
    if n == n[::-1]: return True
    return False

def checkcs(n):
    n = str(n)
    for x in n:
        if x != '0' and x != '2' and x != '4' and x != '6' and x != '8': return False
    return True

def checkdif(n):
    n = str(n)
    tmp = set(n)
    return len(tmp) % 2 == 1

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = int(input())
        for i in range(22, n):
            if thuannghich(i) and checkcs(i) and checkdif(i): print(i, end = ' ')
        print()