#
#  USACO 2022 January - Bronze - Problem 3 - Drought
#

def solve():
	N = int(input())
	h = list(map(int, input().split()))

	if N == 1:
		return 0

	ans = 0

	for _ in range(2):
		for i in range(N - 1):
			if h[i] < h[i + 1]:
				diff = h[i + 1] - h[i]
				if i + 2 >= N:
					return -1
				h[i + 1] -= diff
				h[i + 2] -= diff
				ans += 2 * diff
		if min(h) < 0:
			return -1
		h.reverse()

	if h[0] != h[-1]:
		return -1

	return ans

T = int(input())
for _ in range(T):
	print(solve())