def change(n):
    if len(n) % 3 == 1: return '00' + n
    elif len(n) % 3 == 2: return '0' + n
    else: return n

if __name__ == '__main__':
    n = input()
    n = change(n)
    ans = ''
    for i in range(0, len(n), 3):
        tmp = int(n[i]) * 4 + int(n[i + 1]) * 2 + int(n[i + 2])
        ans += str(tmp)
    print(ans)