# https://www.hackerrank.com/challenges/construct-the-array/problem?isFullScreen=false
#
# Input: n, k, x
# Output: The number of ways to construct such an array.
# 1. The array has n elements such that each element between 1 and k, inclusive.
# 2. The first and last elements of the array to be 1 and x.
# 3. No two adjacent elements of the array can be equal.
#
# Check the valid value at position n-1, we can see:
# 1. if the value at position n-2 is x, then n-1 can be any value except x (k-1 choices)
# 2. if the value at position n-2 is not x, then n-1 can be any value except the value at n-2 and x (k-2 choices)
# Now,
# 1. for the case that position n-2 is x, the possible ways is exactly f(n-2)
# 2. for the case that position n-2 is not x, the possible ways is exactly f(n-1)
# Thus we have:
#   f(n) = (k-2)*f(n-1) + (k-1)*f(n-2)

import os

MOD = 10**9 + 7


def countArray(n, k, x):
    dp = [0] * (n + 1)

    dp[1] = 1 if x == 1 else 0
    dp[2] = 1 if x != 1 else 0

    for i in range(3, n + 1):
        dp[i] = ((k - 2) * dp[i - 1] + (k - 1) * dp[i - 2]) % MOD

    return dp[n]


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    k = int(first_multiple_input[1])
    x = int(first_multiple_input[2])

    answer = countArray(n, k, x)

    fptr.write(str(answer) + "\n")
    fptr.close()
