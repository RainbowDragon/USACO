#
#  USACO 2015 December - Bronze - Problem 1 - Fence Painting
#
import sys

sys.stdin = open("paint.in", "r")
sys.stdout = open("paint.out", "w")

a, b = map(int, input().split())
c, d = map(int, input().split())

total = (b - a) + (d - c)
overlap = max(0, min(b, d) - max(a, c))

print(total - overlap)