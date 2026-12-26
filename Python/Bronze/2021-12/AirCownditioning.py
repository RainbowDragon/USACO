#
#  USACO 2021 December - Bronze - Problem 2 - Air Cownditioning
#

N = int(input())
p = list(map(int, input().split()))
t = list(map(int, input().split()))
d = [p[i] - t[i] for i in range(N)]

ans = 0
prev = 0
for x in d:
	cur = max(x, 0)
	if cur > prev:
		ans += cur - prev
	prev = cur

prev = 0
for x in d:
	cur = max(-x, 0)
	if cur > prev:
		ans += cur - prev
	prev = cur

print(ans)