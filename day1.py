import collections
import math
import sys

def main():
    counts = collections.Counter(int(line) for line in sys.stdin)
    
    print(math.prod(num for (num, _) in counts.most_common(3)))
    print(math.prod(num for (num, _) in counts.most_common()[-3:]))

if __name__ == '__main__':
    main()