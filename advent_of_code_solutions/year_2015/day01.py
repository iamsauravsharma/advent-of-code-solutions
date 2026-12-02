from advent_of_code_py import submit


@submit(2015, 1, 1)
def part_1(data: str) -> int:
    data = data.strip()
    return data.count("(") - data.count(")")


@submit(2015, 1, 2)
def part_2(data: str) -> int:
    data = data.strip()
    current_floor = 0
    for i, movement in enumerate(data):
        if movement == "(":
            current_floor += 1
        else:
            current_floor -= 1
        if current_floor < 0:
            return i + 1
