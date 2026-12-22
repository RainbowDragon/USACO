#
#  USACO 2020 US Open - Bronze - Problem 1 - Social Distancing I
#

import sys

sys.stdin = open("socdist1.in", "r")
sys.stdout = open("socdist1.out", "w")

N = int(input())
s = input()

ones = [i for i, ch in enumerate(s) if ch == "1"]

if not ones:
	print(N - 1)
else:
	existing_min = min(
		(ones[i + 1] - ones[i] for i in range(len(ones) - 1)),
		default = N
	)

	best1_gaps = []
	left_gap = ones[0]
	right_gap = N - 1 - ones[-1]

	if left_gap > 0:
		best1_gaps.append(left_gap)
	if right_gap > 0:
		best1_gaps.append(right_gap)

	for i in range(len(ones) - 1):
		gap = ones[i + 1] - ones[i]
		if gap >= 2:
			best1_gaps.append(gap // 2)

	best1_gaps.sort(reverse=True)

	result = 0
	if len(best1_gaps) >= 2:
		result = max(result, min(existing_min, best1_gaps[1]))

	for i in range(len(ones) - 1):
		gap = ones[i + 1] - ones[i]
		if gap >= 3:
			result = max(result, min(existing_min, gap // 3))

	if left_gap >= 2:
		result = max(result, min(existing_min, left_gap // 2))

	if right_gap >= 2:
		result = max(result, min(existing_min, right_gap // 2))

	print(result)