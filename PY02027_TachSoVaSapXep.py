import re

n = int(input())
a = []
for i in range(n): 
    s = input()
    so = re.findall(r'\d+', s)    
    # tìm tất cả chuỗi con là số trong s (mỗi số có thể nhiều chữ số)
    # r'\d+' nghĩa là: một hoặc nhiều ký tự số (0-9)
    for x in so: 
        a.append(int(x)) # với mỗi chuỗi số tìm được, đổi sang int rồi thêm vào list a
a.sort()
for x in a: print(x)