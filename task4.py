import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, days = int(data[0]), int(data[1])
    weights = list(map(int, data[2:2 + n]))

    def can_ship(capacity):
        used_days = 1
        load = 0
        for w in weights:
            if load + w > capacity:
                used_days += 1
                if used_days > days:
                    return False
                load = w
            else:
                load += w
        return True

    total = sum(weights)
    lo = max(max(weights), (total + days - 1) // days)
    hi = total
    while lo < hi:
        mid = (lo + hi) // 2
        if can_ship(mid):
            hi = mid
        else:
            lo = mid + 1
    print(lo)


main()
