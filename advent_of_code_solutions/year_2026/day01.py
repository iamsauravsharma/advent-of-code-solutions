from collections import Counter

from advent_of_code_py import submit


def count(data: str) -> Counter:
    counter = Counter()
    for val in data.splitlines():
        counter[val] += 1
    return counter


@submit(2026, 1, 1)
def part_1(data: str) -> int:
    counter = count(data)
    top_3 = counter.most_common(3)
    mul = 1
    for value, _ in top_3:
        mul *= int(value)
    return mul


@submit(2026, 1, 2)
def part_2(data: str) -> int:
    counter = count(data)
    least_3 = counter.most_common()[-3:]
    mul = 1
    for value, _ in least_3:
        mul *= int(value)
    return mul
