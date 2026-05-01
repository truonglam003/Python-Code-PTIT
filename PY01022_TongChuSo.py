def tongcs(n):
    sum = 0
    for x in n:
        sum += ord(x) - ord('0')
    return str(sum)

if __name__ == '__main__':
    n = input()
    if len(n) == 1: print(1)
    else:
        cnt = 0
        while len(n) > 1:
            n = tongcs(n)
            cnt += 1
        print(cnt)