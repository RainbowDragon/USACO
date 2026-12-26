#
#  USACO 2019 US Open - Silver - Problem 3 - Fence Planning
#
import sys
from collections import deque

sys.stdin = open("fenceplan.in", "r")
sys.stdout = open("fenceplan.out", "w")

N, M = map(int, input().split())

coords = [(0, 0)]
for _ in range(N):
	x, y = map(int, input().split())
	coords.append((x, y))

adj = [[] for _ in range(N + 1)]
for _ in range(M):
	a, b = map(int, input().split())
	adj[a].append(b)
	adj[b].append(a)

visited = [False] * (N + 1)
min_perimeter = float('inf')

for i in range(1, N + 1):
	if not visited[i]:
		visited[i] = True
		queue = deque([i])

		min_x = max_x = coords[i][0]
		min_y = max_y = coords[i][1]

		while queue:
			cur = queue.popleft()
			x, y = coords[cur]

			min_x = min(min_x, x)
			max_x = max(max_x, x)
			min_y = min(min_y, y)
			max_y = max(max_y, y)

			for nxt in adj[cur]:
				if not visited[nxt]:
					visited[nxt] = True
					queue.append(nxt)

		perimeter = 2 * ((max_x - min_x) + (max_y - min_y))
		min_perimeter = min(min_perimeter, perimeter)

print(min_perimeter)