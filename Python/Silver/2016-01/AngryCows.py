#
#  USACO 2016 January - Silver - Problem 1 - Angry Cows
#
import sys

sys.stdin = open('angry.in', 'r')
sys.stdout = open('angry.out', 'w')

N, K = map(int, input().split())
x = [int(input()) for _ in range(N)]
x.sort()

def can_detonate(R):
	cows = 0
	i = 0

	while i < N:
		cows += 1
		if cows > K:
			return False
		limit = x[i] + 2 * R
		while i < N and x[i] <= limit:
			i += 1

	return True

lo, hi = 0, (x[N - 1] - x[0] + 1) // 2

while lo < hi:
	mid = (lo + hi) // 2
	if can_detonate(mid):
		hi = mid
	else:
		lo = mid + 1

print(lo)