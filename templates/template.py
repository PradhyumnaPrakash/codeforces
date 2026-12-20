# <ID> - <Problem name>
# https://codeforces.com/problemset/problem/<contest>/<letter>
# Rating: | Tags:
# Idea:
# Submit as PyPy 3

import sys
input = sys.stdin.readline


def solve():
    n = int(input())
    a = list(map(int, input().split()))

    # your logic here

    print()


def main():
    t = int(input())  # use t = 1 if the problem has a single test case
    for _ in range(t):
        solve()


main()
