#
#  USACO 2017 January - Silver - Problem 1 - Cow Dance Show
#
import sys
import heapq

sys.stdin = open('cowdance.in', 'r')
sys.stdout = open('cowdance.out', 'w')

N, T_max = map(int, input().split())
d = [int(input()) for _ in range(N)]

def can_finish(k):
	heap = d[:k]
	heapq.heapify(heap)

	for i in range(k, N):
		earliest = heapq.heappop(heap)
		if earliest + d[i] > T_max:
			return False
		heapq.heappush(heap, earliest + d[i])

	return max(heap) <= T_max

lo, hi = 1, N

while lo < hi:
	mid = (lo + hi) // 2
	if can_finish(mid):
		hi = mid
	else:
		lo = mid + 1

print(lo)