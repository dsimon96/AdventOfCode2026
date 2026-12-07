
import sys

def getInput():
    grid = []
    for line in sys.stdin:
        row = [True if ch == '#' else False for ch in line]
        grid.append(row)
    return grid

def countSquares(grid, includeRotated):
    total = 0
    for top in range(len(grid)):
        for left in range(len(grid[top])):
            maxSize = min(len(grid)-1-top, len(grid[top])-1-left)
            for size in range(1, maxSize + 1):
                bottom = top + size
                right = left + size

                maxRotation = size - 1 if includeRotated else 0
                for rotation in range(maxRotation+1):
                    c1 = grid[top][left+rotation]
                    c2 = grid[top+rotation][right]
                    c3 = grid[bottom-rotation][left]
                    c4 = grid[bottom][right-rotation]

                    if c1 and c2 and c3 and c4:
                        total += 1
    return total


def main():
    part = 1
    if len(sys.argv) > 1:
        part = int(sys.argv[1])

    inp = getInput()

    if part == 1:
        print(countSquares(inp, False))
    else:
        print(countSquares(inp, True))


if __name__ == '__main__':
    main()