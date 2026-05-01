n = int(input())
a = list(map(int, input().split()))

pos = 0
for x in a:
    if pos > 0 and (a[pos - 1] + x) % 2 == 0:
        pos -= 1  # xóa phần tử trước đó
    else:
        a[pos] = x
        pos += 1

print(pos)