#
#  USACO 2017 February - Silver - Problem 3 - Why Did the Cow Cross the Road III
#
import sys
from collections import deque

sys.stdin = open("countcross.in", "r")
sys.stdout = open("countcross.out", "w")

N, K, R = map(int, input().split())

roads = set()
for _ in range(R):
	r1, c1, r2, c2 = map(int, input().split())
	roads.add(((r1, c1), (r2, c2)))
	roads.add(((r2, c2), (r1, c1)))

cows = []
for _ in range(K):
	r, c = map(int, input().split())
	cows.append((r, c))

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
comp_id = [[-1] * (N + 1) for _ in range(N + 1)]
cur_comp = 0

for r in range(1, N + 1):
	for c in range(1, N + 1):
		if comp_id[r][c] == -1:
			comp_id[r][c] = cur_comp
			queue = deque([(r, c)])
			while queue:
				x, y = queue.popleft()
				for dx, dy in directions:
					nx, ny = x + dx, y + dy
					if 1 <= nx <= N and 1 <= ny <= N:
						if comp_id[nx][ny] == -1 and ((x, y), (nx, ny)) not in roads:
							comp_id[nx][ny] = cur_comp
							queue.append((nx, ny))
			cur_comp += 1

distant_pairs = 0
for i in range(K):
	for j in range(i + 1, K):
		r1, c1 = cows[i]
		r2, c2 = cows[j]
		if comp_id[r1][c1] != comp_id[r2][c2]:
			distant_pairs += 1

print(distant_pairs)