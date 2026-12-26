#
#  USACO 2021 December - Bronze - Problem 1 - Lonely Photo
#

N = int(input())
s = input()

ans = 0

for i in range(N):
	left = 0
	if i > 0 and s[i - 1] != s[i]:
		left += 1
		j = i - 2
		while j >= 0 and s[j] == s[i - 1]:
			left += 1
			j -= 1

	right = 0
	if i + 1 < N and s[i + 1] != s[i]:
		right += 1
		j = i + 2
		while j < N and s[j] == s[i + 1]:
			right += 1
			j += 1

	ans += left * right + max(left - 1, 0) + max(right - 1, 0)

print(ans)