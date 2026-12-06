# https://www.hackerrank.com/challenges/a-chessboard-game-1/problem?isFullScreen=true

import os


def initBoard(size):
    cells = {}
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            cells[(i, j)] = {
                "W": 0,  # Number of winning cells reachable from this cell
                "L": 0,  # Number of losing cells reachable from this cell
                "status": "U",  # Status of this cell ('U' for unknown, 'L' for losing, 'W' for winning)
            }
    return cells


def initBorders(size):
    borders = []
    # left border
    for j in [-1, 0]:
        for i in range(-1, size + 3):
            borders.append((i, j, "W"))
    # right border
    for j in [size + 1, size + 2]:
        for i in range(-1, size + 3):
            borders.append((i, j, "W"))
    # top border
    for i in [-1, 0]:
        for j in range(1, size + 1):
            borders.append((i, j, "W"))
    # bottom border
    for i in [size + 1, size + 2]:
        for j in range(1, size + 1):
            borders.append((i, j, "W"))
    return borders


def getNeighbours(x, y):
    return [(x + 2, y - 1), (x + 2, y + 1), (x - 1, y + 2), (x + 1, y + 2)]


def compute(size):
    cells = initBoard(size)
    borders = initBorders(size)
    while len(borders) > 0:
        border = borders.pop()
        # print()
        # print("border:", border)
        x, y, status = border
        for nx, ny in getNeighbours(x, y):
            # print("neighbor:", nx, ny)
            if (nx, ny) not in cells:
                continue
            if cells[(nx, ny)]["status"] != "U":
                continue

            # print("state before:", cells[(nx, ny)])
            # 1. update count
            if status == "L":
                cells[(nx, ny)]["L"] += 1
            else:
                cells[(nx, ny)]["W"] += 1
            # 2. update status
            if cells[(nx, ny)]["W"] == 4:
                cells[(nx, ny)]["status"] = "L"
            if cells[(nx, ny)]["L"] > 0:
                cells[(nx, ny)]["status"] = "W"
            # 3. see whether it becomes a border
            if cells[(nx, ny)]["status"] != "U":
                borders.append((nx, ny, cells[(nx, ny)]["status"]))
            # print("state after:", cells[(nx, ny)])
    return cells


def printChessboard(cells, size):
    print()
    for i in range(1, size + 1):
        row = ""
        for j in range(1, size + 1):
            row += cells[(i, j)]["status"] + " "
        print(row)


def chessboardGame(x, y):
    size = 15
    cells = compute(size)
    # printChessboard(cells, size)

    if cells[(x, y)]["status"] == "W":
        return "First"
    return "Second"


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    t = int(input().strip())
    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()
        x = int(first_multiple_input[0])
        y = int(first_multiple_input[1])

        result = chessboardGame(x, y)

        fptr.write(result + "\n")
    fptr.close()
