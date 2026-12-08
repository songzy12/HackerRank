# https://www.hackerrank.com/challenges/poker-nim-1/problem?isFullScreen=true


import os


def computeNimSum(pile):
    xor_sum = 0
    for stones in pile:
        xor_sum ^= stones
    return xor_sum


def pokerNim(k, c):
    xor_sum = computeNimSum(c)

    if xor_sum != 0:
        return "First"
    return "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        k = int(first_multiple_input[1])

        c = list(map(int, input().rstrip().split()))

        result = pokerNim(k, c)

        fptr.write(result + '\n')

    fptr.close()