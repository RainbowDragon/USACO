#
#  USACO 2022 February - Bronze - Problem 1 - Sleeping in Class
#

def solve():
	N = int(input())
	a = list(map(int, input().split()))
	total = sum(a)

	if total == 0:
		return 0

	for k in range(N, 0, -1):
		if total % k != 0:
			continue

		target = total // k
		cur = 0
		ok = True

		for x in a:
			cur += x
			if cur > target:
				ok = False
				break
			if cur == target:
				cur = 0

		if ok:
			return N - k

	return N - 1

T = int(input())
for _ in range(T):
	print(solve())