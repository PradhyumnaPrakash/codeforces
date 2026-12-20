# 4A - Watermelon
# https://codeforces.com/problemset/problem/4/A
# Rating: 800| Tags: math, brute force
# Idea: Run a loop from 1 to n and check i and n-i
# Submit as PyPy 3

import sys
input = sys.stdin.readline


def solve():
    n = int(input())

    # your logic here

    for i in range(1, n):
        if (i%2 == 0 and (n-i)%2 == 0):
            print("YES")
            return 

    print("NO")

def main():
    t = 1  # use t = 1 if the problem has a single test case
    for _ in range(t):
        solve()


main()
