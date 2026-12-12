#
#  USACO 2019 February - Silver - Problem 2 - Painting the Barn
#
import sys

sys.stdin = open('paintbarn.in', 'r')
sys.stdout = open('paintbarn.out', 'w')

N, K = map(int, input().split())

MAX_W = 1000

diff = [[0] * (MAX_W + 2) for _ in range(MAX_W + 2)]

for _ in range(N):
	x1, y1, x2, y2 = map(int, input().split())
	diff[x1][y1] += 1
	diff[x2][y1] -= 1
	diff[x1][y2] -= 1
	diff[x2][y2] += 1

result = 0

for i in range(MAX_W + 1):
	for j in range(MAX_W + 1):
		if i > 0:
			diff[i][j] += diff[i - 1][j]
		if j > 0:
			diff[i][j] += diff[i][j - 1]
		if i > 0 and j > 0:
			diff[i][j] -= diff[i - 1][j - 1]

		if diff[i][j] == K:
			result += 1

print(result)