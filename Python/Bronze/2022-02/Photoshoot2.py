#
#  USACO 2022 February - Bronze - Problem 2 - Photoshoot 2
#

N = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

target_pos = [0] * (N + 1)
for i in range(N):
    target_pos[b[i]] = i

mapped_a = [target_pos[x] for x in a]

max_so_far = -1
moves = 0

for pos in mapped_a:
    if pos < max_so_far:
        moves += 1
    else:
        max_so_far = pos

print(moves)