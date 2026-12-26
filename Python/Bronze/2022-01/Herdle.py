#
#  USACO 2022 January - Bronze - Problem 1 - Herdle
#

answer = ''.join(input() for _ in range(3))
guess = ''.join(input() for _ in range(3))

green = sum(answer[i] == guess[i] for i in range(9))

total = 0
for c in set(answer):
	total += min(answer.count(c), guess.count(c))

yellow = total - green

print(green)
print(yellow)