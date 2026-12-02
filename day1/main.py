from collections import Counter
import sys

def load_values(path: str) -> Counter:
    with open(path) as file:
        return Counter(line.strip() for line in file)

def most_often(c: Counter) -> int:
    result = 1
    for id in c.most_common(3):
        result = result * int(id[0])
    return result


def least_often(c: Counter) -> int:
    result = 1
    for id in c.most_common()[-3:]:
        result = result * int(id[0])
    return result


def main():
    c = load_values(sys.argv[1])
    print(most_often(c))
    print(least_often(c))

if __name__ == "__main__":
    main()
