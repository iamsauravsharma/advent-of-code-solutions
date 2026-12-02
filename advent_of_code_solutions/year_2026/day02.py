from advent_of_code_py import submit, solve
from collections import Counter

POS = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


def count_distance(data: str) -> int:
    current_waypoint = "r"
    distance = 0
    for instruct in data.strip():
        waypoint_index = POS[current_waypoint]
        instruct_index = POS[instruct]
        if instruct_index == waypoint_index:
            distance += 6
        if instruct_index > waypoint_index:
            distance += instruct_index - waypoint_index
        elif instruct_index < waypoint_index:
            distance += 6 - waypoint_index + instruct_index
        current_waypoint = instruct
    return distance


@submit(2026, 2, 1)
def part_1(data: str) -> int:
    return count_distance(data)


@submit(2026, 2, 2)
def part_2(data: str) -> int:
    data = data.strip()
    arrange_order = ["r", "v", "b", "g", "y", "o"]
    arrange_data = sorted(data, key=lambda x: arrange_order.index(x))
    return count_distance("".join(arrange_data))
