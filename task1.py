import sys
from bisect import bisect_left


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    nums = list(map(int, data[2:2 + n]))
    print(bisect_left(nums, target))


main()
