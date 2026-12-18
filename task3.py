import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]) if data else 0
    starts = map(int, data[1:1 + 2 * n:2])
    ends = map(int, data[2:2 + 2 * n:2])
    intervals = sorted(zip(starts, ends))

    out = []
    cur_start = cur_end = None
    for s, e in intervals:
        if cur_start is None:
            cur_start, cur_end = s, e
        elif s <= cur_end:  
            if e > cur_end:
                cur_end = e
        else:
            out.append(f"{cur_start} {cur_end}")
            cur_start, cur_end = s, e
    if cur_start is not None:
        out.append(f"{cur_start} {cur_end}")

    if out:
        print("\n".join(out))


main()
