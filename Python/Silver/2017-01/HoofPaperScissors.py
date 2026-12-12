#
#  USACO 2017 January - Silver - Problem 2 - Hoof, Paper, Scissors
#
import sys

sys.stdin = open('hps.in', 'r')
sys.stdout = open('hps.out', 'w')

N = int(input())

H = [0] * (N + 1)
P = [0] * (N + 1)
S = [0] * (N + 1)

for i in range(1, N + 1):
	gesture = input()

	H[i] = H[i - 1]
	P[i] = P[i - 1]
	S[i] = S[i - 1]

	if gesture == 'H':
		H[i] += 1
	elif gesture == 'P':
		P[i] += 1
	else:
		S[i] += 1

result = 0

for i in range(1, N + 1):
	before = max(H[i], P[i], S[i])
	after = max(H[N] - H[i], P[N] - P[i], S[N] - S[i])
	result = max(result, before + after)

print(result)