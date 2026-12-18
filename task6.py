import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]) if data else 0
    starts = sorted(map(int, data[1:1 + 2 * n:2]))
    ends = sorted(map(int, data[2:2 + 2 * n:2]))

    rooms = 0
    j = 0  
    for s in starts:
        if s >= ends[j]: 
            j += 1
        else:
            rooms += 1
    print(rooms)


main()
