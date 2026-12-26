#
#  USACO 2022 January - Bronze - Problem 2 - Non-Transitive Dice
#

def beats(d1, d2):
	wins = 0
	losses = 0
	for a in d1:
		for b in d2:
			if a > b:
				wins += 1
			elif a < b:
				losses += 1
	return wins > losses

T = int(input())

for _ in range(T):
	nums = list(map(int, input().split()))
	A = nums[:4]
	B = nums[4:]

	if beats(B, A):
		A, B = B, A
	elif not beats(A, B):
		print("no")
		continue

	found = False
	for c1 in range(1, 11):
		for c2 in range(c1, 11):
			for c3 in range(c2, 11):
				for c4 in range(c3, 11):
					C = [c1, c2, c3, c4]
					if beats(B, C) and beats(C, A):
						found = True
						break
				if found:
					break
			if found:
				break
		if found:
			break

	print("yes" if found else "no")