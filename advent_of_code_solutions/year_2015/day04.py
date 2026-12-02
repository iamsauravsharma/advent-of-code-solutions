from hashlib import md5

from advent_of_code_py import submit


@submit(2015, 4, 1)
def part_1(data: str) -> int:
    data = data.strip()
    val = 1
    while True:
        if md5(f"{data}{val}".encode()).hexdigest().startswith(5 * "0"):
            return val
        val += 1


@submit(2015, 4, 2)
def part_2(data: str) -> int:
    data = data.strip()
    val = 1
    while True:
        if md5(f"{data}{val}".encode()).hexdigest().startswith(6 * "0"):
            return val
        val += 1
