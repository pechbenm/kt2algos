import sys
from itertools import accumulate


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    prefix = [0]
    prefix.extend(accumulate(map(int, data[1:1 + n])))
    q = int(data[1 + n])
    pos = 2 + n
    out = []
    for _ in range(q):
        left = int(data[pos])
        right = int(data[pos + 1])
        pos += 2
        out.append(prefix[right + 1] - prefix[left])
    print("\n".join(map(str, out)))


main()
