#
#  USACO 2019 February - Silver - Problem 2 - Sleepy Cow Herding
#
import sys

sys.stdin = open("herding.in", "r")
sys.stdout = open("herding.out", "w")

N = int(input())

cows = [int(input()) for _ in range(N)]

cows.sort()

if (cows[N - 2] - cows[0] == N - 2 and cows[N - 1] - cows[N - 2] > 2) or \
   (cows[N - 1] - cows[1] == N - 2 and cows[1] - cows[0] > 2):
	min_moves = 2
else:
	max_in_window = 0
	right = 0
	for left in range(N):
		while right < N and cows[right] - cows[left] <= N - 1:
			right += 1
		max_in_window = max(max_in_window, right - left)
	min_moves = N - max_in_window

max_moves = max(cows[N - 2] - cows[0], cows[N - 1] - cows[1]) - (N - 2)

print(min_moves)
print(max_moves)