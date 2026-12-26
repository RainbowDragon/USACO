#
#  USACO 2016 January - Silver - Problem 2 - Subsequences Summing to Sevens
#
import sys

sys.stdin = open("div7.in", "r")
sys.stdout = open("div7.out", "w")

N = int(input())

first_seen = [-1] * 7
first_seen[0] = 0

prefix_mod = 0
max_len = 0

for i in range(1, N + 1):
	cow_id = int(input())
	prefix_mod = (prefix_mod + cow_id) % 7

	if first_seen[prefix_mod] == -1:
		first_seen[prefix_mod] = i
	else:
		max_len = max(max_len, i - first_seen[prefix_mod])

print(max_len)