#
#  USACO 2016 US Open - Silver - Problem 3 - Closing the Farm
#
import sys
from collections import deque

sys.stdin = open('closing.in', 'r')
sys.stdout = open('closing.out', 'w')

N, M = map(int, input().split())

adj = [[] for _ in range(N + 1)]
for _ in range(M):
	u, v = map(int, input().split())
	adj[u].append(v)
	adj[v].append(u)

order = [int(input()) for _ in range(N)]
closed = [False] * (N + 1)

def is_connected(start, remaining):
	visited = [False] * (N + 1)
	visited[start] = True
	queue = deque([start])
	count = 1

	while queue:
		node = queue.popleft()
		for neighbor in adj[node]:
			if not closed[neighbor] and not visited[neighbor]:
				visited[neighbor] = True
				count += 1
				queue.append(neighbor)

	return count == remaining

last_barn = order[-1]

for i in range(N):
	if is_connected(last_barn, N - i):
		print("YES")
	else:
		print("NO")
	closed[order[i]] = True