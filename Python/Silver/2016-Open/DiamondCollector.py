#
#  USACO 2016 US Open - Silver - Problem 2 - Diamond Collector
#
import sys

sys.stdin = open("diamond.in", "r")
sys.stdout = open("diamond.out", "w")

N, K = map(int, input().split())

diamonds = [int(input()) for _ in range(N)]

diamonds.sort()

can_take = [0] * N

right = 0
for left in range(N):
	while right < N and diamonds[right] - diamonds[left] <= K:
		right += 1
	can_take[left] = right - left

max_after = [0] * (N + 1)
for i in range(N - 1, -1, -1):
	max_after[i] = max(max_after[i + 1], can_take[i])

result = 0
for i in range(N):
	result = max(result, can_take[i] + max_after[i + can_take[i]])

print(result)