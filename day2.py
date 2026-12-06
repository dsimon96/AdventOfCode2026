import collections
import math
import sys

PATTERN = "roygbv"

def part1(program):
    pos = 0
    dist = 0
    for ch in program:
        npos = PATTERN.index(ch)
        dist += npos - pos
        if npos <= pos:
            dist += len(PATTERN)
        pos = npos
    
    return dist

def part2(program):
    counts = collections.Counter(program)

    prev = 0
    dist = 0
    for i in range(0, -len(PATTERN), -1):
        ch = PATTERN[i]
        if ch not in counts: continue

        dist += len(PATTERN) - prev + i
        dist += len(PATTERN) * (counts[ch] - 1)
        prev = i

    return dist

def main():
    if len(sys.argv) < 2:
        part = 1
    else:
        part = int(sys.argv[1])

    program = sys.stdin.read().strip()

    if part == 1:
        print(part1(program))
    else:
        print(part2(program))

if __name__ == '__main__':
    main()