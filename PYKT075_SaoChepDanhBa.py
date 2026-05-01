def get_sort_key(name: str):
    parts = name.split()
    last = parts[-1].lower() if parts else ""
    middle = " ".join(parts[1:-1]).lower() if len(parts) > 2 else ""
    first = parts[0].lower() if parts else ""
    return (last, middle, first)

f = open('SOTAY.txt', 'r')
line = [line.strip() for line in f if line.strip()]
a, i, date = [], 0, ''
while(i < len(line)):
    if line[i].startswith('Ngay'):
        tmp = line[i].split()
        date = tmp[1]
        i += 1
    else:
        name = line[i]
        number = line[i + 1]
        a.append((name, number, date))
        i += 2
a.sort(key = lambda x : get_sort_key(x[0]))
f2 = open('DIENTHOAI.txt', 'w')
for name, phone, date in a:
    f2.write(f"{name}: {phone} {date}\n")