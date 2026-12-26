#
#  USACO 2025 US Open - Bronze - Problem 1 - Hoof Paper Scissors Minus One
#

N, M = map(int, input().split())

beat_by = [0] * (N + 1)

for i in range(1, N + 1):
	row = input()
	for j in range(1, i + 1):
		ch = row[j - 1]
		if ch == "W":
			beat_by[j] |= 1 << i
		elif ch == "L":
			beat_by[i] |= 1 << j

total_pairs = N * N

for _ in range(M):
	s1, s2 = map(int, input().split())
	c = bin(beat_by[s1] & beat_by[s2]).count("1")
	print(total_pairs - (N - c) * (N - c))