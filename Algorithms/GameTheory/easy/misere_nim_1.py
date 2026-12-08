# https://www.hackerrank.com/challenges/misere-nim-1/problem?isFullScreen=true
#
# https://github.com/trifle-labs/howtowin.games/blob/main/games/misere-nim.md

import os


def computeNimSum(s):
    xor_sum = 0
    for stones in s:
        xor_sum ^= stones
    return xor_sum


def checkS(s):
    return all(stones == 1 for stones in s)


def misereNim(s):
    s = list(filter(lambda x: x != 0, s))

    if checkS(s):
        return "First" if len(s) % 2 == 0 else "Second"

    xor_sum = computeNimSum(s)
    return "First" if xor_sum != 0 else "Second"


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        s = list(map(int, input().rstrip().split()))

        result = misereNim(s)

        fptr.write(result + "\n")

    fptr.close()
