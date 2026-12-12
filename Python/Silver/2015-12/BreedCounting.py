#
#  USACO 2015 December - Silver - Problem 3 - Breed Counting
#
import sys

sys.stdin = open('bcount.in', 'r')
sys.stdout = open('bcount.out', 'w')

N, Q = map(int, input().split())

H = [0] * (N + 1)
G = [0] * (N + 1)
J = [0] * (N + 1)

for i in range(1, N + 1):
	breed = int(input())

	H[i] = H[i - 1]
	G[i] = G[i - 1]
	J[i] = J[i - 1]

	if breed == 1:
		H[i] += 1
	elif breed == 2:
		G[i] += 1
	else:
		J[i] += 1

for _ in range(Q):
	a, b = map(int, input().split())
	print(H[b] - H[a - 1], G[b] - G[a - 1], J[b] - J[a - 1])