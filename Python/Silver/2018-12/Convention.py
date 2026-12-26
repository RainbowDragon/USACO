#
#  USACO 2018 December - Silver - Problem 1 - Convention
#
import sys

sys.stdin = open('convention.in', 'r')
sys.stdout = open('convention.out', 'w')

N, M, C = map(int, input().split())
t = list(map(int, input().split()))
t.sort()

def can_wait(max_wait):
	buses = 1
	first_arrival = t[0]
	first_idx = 0

	for i in range(1, N):
		if t[i] - first_arrival > max_wait or i + 1 - first_idx > C:
			buses += 1
			first_arrival = t[i]
			first_idx = i

	return buses <= M

lo, hi = 0, t[N - 1] - t[0]

while lo < hi:
	mid = (lo + hi) // 2
	if can_wait(mid):
		hi = mid
	else:
		lo = mid + 1

print(lo)