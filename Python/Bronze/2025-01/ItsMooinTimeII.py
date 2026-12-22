#
#  USACO 2025 January - Bronze - Problem 2 - It's Mooin' Time II
#

N = int(input())
a = list(map(int, input().split()))

right_count = {}
for x in a:
	right_count[x] = right_count.get(x, 0) + 1

seen_left = set()
total_moos = 0

for y in a:
	if right_count[y] == 2:
		total_moos += len(seen_left)
		if y in seen_left:
			total_moos -= 1

	right_count[y] -= 1
	seen_left.add(y)

print(total_moos)