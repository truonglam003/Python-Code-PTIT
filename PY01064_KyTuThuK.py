def find_chr(n, k):
    while n > 1:
        mid = 2 ** (n - 1)
        if k == mid:
            return chr(ord('A') + n - 1)    # nếu k trùng đúng vị trí giữa thì trả về chữ cái thứ n
        elif k < mid:
            n -= 1          # chỉ cần xét S(n-1) (vị trí k không đổi)
        else:
            k -= mid        # bỏ phần bên trái (và ký tự giữa), chuyển k thành 1..length(S(n-1))
            n -= 1          # tiếp tục xét S(n-1)
    return 'A'              # khi n == 1, S(1) = "A"

T = int(input())
for _ in range(T):
    n, k = map(int, input().split())
    print(find_chr(n, k))
