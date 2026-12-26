# https://www.hackerrank.com/challenges/candies/problem?isFullScreen=true
#
# Note that when two children have equal rating, they are allowed to have different number of candies.


import os

def isLocalMin(index, arr):
    if index == 0:
        return arr[index] <= arr[index + 1]
    elif index == len(arr) - 1:
        return arr[index] <= arr[index - 1]
    else:
        return arr[index] <= arr[index - 1] and arr[index] <= arr[index + 1]


def findLocalMins(n, arr):
    local_mins = []
    for i in range(n):
        if isLocalMin(i, arr):
            local_mins.append(i)
    return local_mins

def populateLeft(index, arr, candies):
    cur_count = 1
    for i in range(index - 1, -1, -1):
        if arr[i] > arr[i + 1]:
            cur_count += 1
            candies[i] = cur_count if candies[i] is None else max(candies[i], cur_count)
        else:
            break

def populateRight(index, arr, candies):
    cur_count = 1
    for i in range(index + 1, len(arr)):
        if arr[i] > arr[i - 1]:
            cur_count += 1
            candies[i] = cur_count if candies[i] is None else max(candies[i], cur_count)
        else:
            break

def candies(n, arr):
    candies = [None] * n

    local_mins = findLocalMins(n, arr)
    for local_min in local_mins:
        candies[local_min] = 1
        populateLeft(local_min, arr, candies)
        populateRight(local_min, arr, candies)

    return sum(candies)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr_item = int(input().strip())
        arr.append(arr_item)

    result = candies(n, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
