#
#  USACO 2025 January - Silver - Problem 2 - Farmer John's Favorite Operation
#

T = int(input())

for _ in range(T):
	N, M = map(int, input().split())
	a = [int(x) % M for x in input().split()]
	a.sort()

	b = a + [x + M for x in a]

	prefix = [0] * (2 * N + 1)
	for i in range(2 * N):
		prefix[i + 1] = prefix[i] + b[i]

	ans = float('inf')

	for i in range(N):
		mid = i + N // 2
		left_sum = b[mid] * (mid - i) - (prefix[mid] - prefix[i])
		right_sum = (prefix[i + N] - prefix[mid + 1]) - b[mid] * (i + N - 1 - mid)
		ans = min(ans, left_sum + right_sum)

	print(ans)