#
#  USACO 2018 US Open - Bronze - Problem 1 - Team Tic Tac Toe
#
import sys

sys.stdin = open("tttt.in", "r")
sys.stdout = open("tttt.out", "w")

grid = [input() for _ in range(3)]

lines = [
	# Rows
	(grid[0][0], grid[0][1], grid[0][2]),
	(grid[1][0], grid[1][1], grid[1][2]),
	(grid[2][0], grid[2][1], grid[2][2]),
	# Columns
	(grid[0][0], grid[1][0], grid[2][0]),
	(grid[0][1], grid[1][1], grid[2][1]),
	(grid[0][2], grid[1][2], grid[2][2]),
	# Diagonals
	(grid[0][0], grid[1][1], grid[2][2]),
	(grid[0][2], grid[1][1], grid[2][0])
]

single_winners = set()
team_winners = set()

for line in lines:
	cows = set(line)
	if len(cows) == 1:
		single_winners.add(tuple(cows))
	elif len(cows) == 2:
		team_winners.add(tuple(sorted(cows)))

print(len(single_winners))
print(len(team_winners))