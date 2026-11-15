# https://www.hackerrank.com/challenges/die-hard-3/problem?isFullScreen=false
#
# Given 2 jugs of capacity a and b gallons, and an infinite supply of water,
# can you fill one of the jugs with exactly c gallons of water ?
#
# 裴蜀定理 (Bézout's identity)
# https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity
#
# The Concrete Algorithm
#
# Given an integer solution $(x, y)$ to the equation $ax + by = c$ (where $c > 0$):
# * **Positive coefficient ($x > 0$):** Fill jug $a$ from the source $x$ times.
# * **Negative coefficient ($y < 0$):** Empty jug $b$ onto the ground $|y|$ times.
#
# Execution Loop (assuming $x > 0$ and $y < 0$)
# 1. **Fill:** Whenever jug $a$ is empty, fill it completely from the source (occurs $x$ times in total).
# 2. **Pour:** Pour as much water as possible from jug $a$ into jug $b$.
# 3. **Empty:** Whenever jug $b$ becomes completely full, empty it onto the ground (occurs $|y|$ times in total).
# 4. **Terminate:** Stop immediately once either jug contains $c$ gallons.
# *(Note: If $y > 0$ and $x < 0$, swap the roles of the jugs: fill $b$ whenever it is empty, pour into $a$, and empty $a$ whenever it is full.)*

import math
import os


def solve(a, b, c):
    return c % math.gcd(a, b) == 0 and c <= max(a, b)


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    t = int(input().strip())
    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()
        a = int(first_multiple_input[0])
        b = int(first_multiple_input[1])
        c = int(first_multiple_input[2])

        result = solve(a, b, c)

        fptr.write("YES\n" if result else "NO\n")
    fptr.close()
