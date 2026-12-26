#
#  USACO 2020 US Open - Silver - Problem 1 - Social Distancing
#
import sys

sys.stdin = open('socdist.in', 'r')
sys.stdout = open('socdist.out', 'w')

N, M = map(int, input().split())
intervals = [tuple(map(int, input().split())) for _ in range(M)]
intervals.sort()

def can_place(D):
	placed = 0
	cur = intervals[0][0] - D

	for a, b in intervals:
		if cur + D <= b:
			pos = max(a, cur + D)
			count = (b - pos) // D + 1
			placed += count
			if placed >= N:
				return True
			cur = pos + (count - 1) * D

	return False

lo, hi = 1, intervals[-1][1] - intervals[0][0]

while lo < hi:
	mid = (lo + hi + 1) // 2
	if can_place(mid):
		lo = mid
	else:
		hi = mid - 1

print(lo)