# https://www.hackerrank.com/challenges/nimble-game-1/problem?isFullScreen=true
#
# Related: Staircase Nim
#!/bin/python3


import os


def computeNimSum(s):
    xor_sum = 0
    for i, stones in enumerate(s):
        xor_sum ^= (stones % 2) * i
    return xor_sum


def nimbleGame(s):
    xor_sum = computeNimSum(s)

    if xor_sum != 0:
        return "First"
    return "Second"


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        s = list(map(int, input().rstrip().split()))

        result = nimbleGame(s)

        fptr.write(result + "\n")

    fptr.close()
