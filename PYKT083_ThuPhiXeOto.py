def gia(xe, ghe):
    if xe == 'Xe_con' and ghe == 5: return 10000
    elif xe == 'Xe_con' and ghe == 7: return 15000
    elif xe == 'Xe_tai' and ghe == 2: return 20000
    elif xe == 'Xe_khach' and ghe == 29: return 50000
    else: return 70000

n = int(input())
a = {}
for _ in range(n):
    bien, xe, ghe, trangthai, lich = input().split()
    ghe = int(ghe)
    if trangthai == 'IN':
        if lich not in a:
            a[lich] = gia(xe, ghe)
        else:
            a[lich] += gia(xe, ghe)
for date, price in a.items():
    print('{}: {}'.format(date, price))