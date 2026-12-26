#
#  USACO 2017 US Open - Silver - Problem 1 - Paired Up
#
import sys

sys.stdin = open("pairup.in", "r")
sys.stdout = open("pairup.out", "w")

N = int(input())

cows = []
for _ in range(N):
	x, y = map(int, input().split())
	cows.append([y, x])

cows.sort()

left = 0
right = N - 1
max_time = 0

while left <= right:
	paired = min(cows[left][1], cows[right][1])
	if left == right:
		paired //= 2

	max_time = max(max_time, cows[left][0] + cows[right][0])
	cows[left][1] -= paired
	cows[right][1] -= paired

	if cows[left][1] == 0:
		left += 1
	if cows[right][1] == 0:
		right -= 1

print(max_time)