from advent_of_code_py import submit


def length_width_height(dimension: str) -> tuple[int, int, int]:
    length, width, height = dimension.split("x")
    return int(length), int(width), int(height)


@submit(2015, 2, 1)
def part_1(data: str) -> int:
    total_area = 0
    for dimension in data.splitlines():
        length, width, height = length_width_height(dimension)
        area_1, area_2, area_3 = length * width, length * height, width * height
        total_area += 2 * area_1 + 2 * area_2 + 2 * area_3 + min(area_1, area_2, area_3)
    return total_area


@submit(2015, 2, 2)
def part_2(data: str) -> int:
    total_ribbon = 0
    for dimension in data.splitlines():
        length, width, height = length_width_height(dimension)
        perm_1, perm_2, perm_3 = (
            2 * (length + width),
            2 * (length + height),
            2 * (width + height),
        )
        total_ribbon += length * width * height + min(perm_1, perm_2, perm_3)
    return total_ribbon
