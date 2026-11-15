# https://www.hackerrank.com/challenges/possible-path/
#
# Is this exactly gcd?
import os


def compute_gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def solve(a, b, x, y):
    return compute_gcd(a, b) == compute_gcd(x, y)


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    t = int(input().strip())
    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()
        a = int(first_multiple_input[0])
        b = int(first_multiple_input[1])
        x = int(first_multiple_input[2])
        y = int(first_multiple_input[3])

        result = solve(a, b, x, y)

        fptr.write("YES\n" if result else "NO\n")
    fptr.close()
