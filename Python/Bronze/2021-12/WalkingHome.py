#
#  USACO 2021 December - Bronze - Problem 3 - Walking Home
#

T = int(input())

for _ in range(T):
	N, K = map(int, input().split())
	grid = [input() for _ in range(N)]

	ans = 0

	# K >= 1: 1 turn (R-D or D-R)
	if K >= 1:
		# R-D
		if all(grid[0][c] == '.' for c in range(N)) and all(grid[r][N - 1] == '.' for r in range(N)):
			ans += 1
		# D-R
		if all(grid[r][0] == '.' for r in range(N)) and all(grid[N - 1][c] == '.' for c in range(N)):
			ans += 1

	# K >= 2: 2 turns (R-D-R or D-R-D)
	if K >= 2:
		# R-D-R: D at c (1 <= c <= N - 2)
		for c in range(1, N - 1):
			if (all(grid[0][j] == '.' for j in range(c + 1)) and
				all(grid[i][c] == '.' for i in range(N)) and
				all(grid[N - 1][j] == '.' for j in range(c, N))):
				ans += 1
		# D-R-D: R at r (1 <= r <= N - 2)
		for r in range(1, N - 1):
			if (all(grid[i][0] == '.' for i in range(r + 1)) and
				all(grid[r][j] == '.' for j in range(N)) and
				all(grid[i][N - 1] == '.' for i in range(r, N))):
				ans += 1

	# K >= 3: 3 turns (R-D-R-D or D-R-D-R)
	if K >= 3:
		# R-D-R-D: D at c and R at r
		for r in range(1, N - 1):
			for c in range(1, N - 1):
				if (all(grid[0][j] == '.' for j in range(c + 1)) and
					all(grid[i][c] == '.' for i in range(r + 1)) and
					all(grid[r][j] == '.' for j in range(c, N)) and
					all(grid[i][N - 1] == '.' for i in range(r, N))):
					ans += 1
		# D-R-D-R: R at r and D at c
		for r in range(1, N - 1):
			for c in range(1, N - 1):
				if (all(grid[i][0] == '.' for i in range(r + 1)) and
					all(grid[r][j] == '.' for j in range(c + 1)) and
					all(grid[i][c] == '.' for i in range(r, N)) and
					all(grid[N - 1][j] == '.' for j in range(c, N))):
					ans += 1

	print(ans)