M, N = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(M)]

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

risk = [[0] * N for _ in range(M)]

for i in range(M):
    for j in range(N):
        if A[i][j] == -1:
            for k in range(8):
                ni, nj = i + dx[k], j + dy[k]
                if 0 <= ni < M and 0 <= nj < N and A[ni][nj] != -1:
                    risk[ni][nj] = 1

total_risk = sum(sum(row) for row in risk)
print(total_risk)