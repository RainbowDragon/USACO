#
#  USACO 2023 February - Silver - Problem 2 - Cow-libi
#
import bisect

G, N = map(int, input().split())

grazings = []
for _ in range(G):
	x, y, t = map(int, input().split())
	grazings.append((t, x, y))

grazings.sort()
times = [g[0] for g in grazings]

def reachable(a, b):
	t1, x1, y1 = a
	t2, x2, y2 = b
	dt = t1 - t2
	dx = x1 - x2
	dy = y1 - y2
	return dx * dx + dy * dy <= dt * dt

innocent = 0

for _ in range(N):
	x, y, t = map(int, input().split())
	alibi = (t, x, y)
	idx = bisect.bisect_left(times, t)

	ok = True
	if idx > 0 and not reachable(alibi, grazings[idx - 1]):
		ok = False
	if idx < G and not reachable(alibi, grazings[idx]):
		ok = False

	if not ok:
		innocent += 1

print(innocent)