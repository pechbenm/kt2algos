import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])

    seen = {0: 1}  
    prefix = 0
    answer = 0
    for token in data[2:2 + n]:
        prefix += int(token)
        answer += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    print(answer)


main()
