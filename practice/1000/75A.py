# 75A - Life Without Zeros
# https://codeforces.com/problemset/problem/<contest>/<letter>
# Rating: 1000 | Tags: implementation
# Idea: Manually remove each zeroes by using % and / and check
# Submit as PyPy 3

import sys
input = sys.stdin.readline


def solve():
    a = int(input())
    b = int(input())

    c = a+b 

    new_a = 0
    new_b = 0
    new_c = 0
    a_counter = 0
    b_counter = 0
    c_counter = 0

    while (a>0 and b>0):
        temp_a = int(a%10)
        temp_b = int(b%10) 
        temp_c = int(c%10)

        if (temp_a != 0):
            new_a += temp_a * (10**a_counter)
            a_counter+=1

        if (temp_b != 0):
            new_b += temp_b * (10**b_counter)
            b_counter+=1 

        if (temp_c != 0):
                new_c += temp_c * (10**c_counter)
                c_counter+=1 
    

        a = a/10
        b = b/10
        c = c/10

    if (new_a + new_b) == new_c:
        print("YES")
    else:
        print("NO")


def main():
    t = 1  # use t = 1 if the problem has a single test case
    for _ in range(t):
        solve()


main()
