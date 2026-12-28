#
#  USACO 2022 February - Bronze - Problem 3 - Blocks
#
from itertools import permutations

N = int(input())
blocks = [set(input()) for _ in range(4)]

for _ in range(N):
	word = input()
	k = len(word)
	ok = False

	for perm in permutations(blocks, k):
		if all(word[i] in perm[i] for i in range(k)):
			ok = True
			break

	print("YES" if ok else "NO")