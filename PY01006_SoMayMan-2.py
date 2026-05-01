def lucky(n):
    for x in n:
        if x not in('4', '7'): return False
    return True

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        n = input()
        if lucky(n): print("YES")
        else: print("NO")