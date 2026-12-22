#
#  USACO 2015 December - Silver - Problem 1 - Switching on the Lights
#
import sys
from collections import deque

sys.stdin = open('lightson.in', 'r')
sys.stdout = open('lightson.out', 'w')

N, M = map(int, input().split())

switches = [[[] for _ in range(N + 1)] for _ in range(N + 1)]
for _ in range(M):
	x, y, a, b = map(int, input().split())
	switches[x][y].append((a, b))

queue = deque([(1, 1)])
visited = set([(1, 1)])
lit = set([(1, 1)])

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while queue:
	x, y = queue.popleft()

	for a, b in switches[x][y]:
		next_state = (a, b)
		if next_state not in lit:
			lit.add(next_state)
			if next_state not in visited:
				for dx, dy in directions:
					if (a + dx, b + dy) in visited:
						visited.add(next_state)
						queue.append(next_state)
						break

	for dx, dy in directions:
		nx, ny = x + dx, y + dy
		next_state = (nx, ny)
		if 1 <= nx <= N and 1 <= ny <= N:
			if next_state in lit and next_state not in visited:
				visited.add(next_state)
				queue.append(next_state)

print(len(lit))