#
#  USACO 2017 January - Bronze - Problem 1 - Don't Be Last!
#
import sys

sys.stdin = open('notlast.in', 'r')
sys.stdout = open('notlast.out', 'w')

N = int(input())

cows = {
	"Bessie": 0,
	"Elsie": 0,
	"Daisy": 0,
	"Gertie": 0,
	"Annabelle": 0,
	"Maggie": 0,
	"Henrietta": 0
}

for _ in range(N):
	name, amount = input().split()
	cows[name] += int(amount)

min_milk = min(cows.values())
second_candidates = [milk for milk in cows.values() if milk > min_milk]

if not second_candidates:
	print('Tie')
else:
	second_min = min(second_candidates)
	winners = [name for name, milk in cows.items() if milk == second_min]
	if len(winners) == 1:
		print(winners[0])
	else:
		print('Tie')