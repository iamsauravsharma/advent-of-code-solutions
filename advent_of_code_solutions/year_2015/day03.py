from collections import Counter

from advent_of_code_py import submit


def get_new_pos(x: int, y: int, movement: str) -> tuple[int, int]:
    if movement == "^":
        y += 1
    elif movement == "v":
        y -= 1
    elif movement == ">":
        x += 1
    else:
        x -= 1
    return x, y


@submit(2015, 3, 1)
def part_1(data: str) -> int:
    data = data.strip()
    counter = Counter()
    x, y = 0, 0
    counter[(x, y)] = +1
    for movement in data:
        x, y = get_new_pos(x, y, movement)
        counter[(x, y)] += 1
    return len(counter.keys())


@submit(2015, 3, 2)
def part_2(data: str) -> int:
    data = data.strip()
    counter = Counter()
    santa_x, santa_y = 0, 0
    robot_x, robot_y = 0, 0
    counter[(santa_x, santa_y)] = +1
    counter[(robot_x, robot_y)] = +1
    for index in range(0, len(data), 2):
        santa_x, santa_y = get_new_pos(santa_x, santa_y, data[index])
        robot_x, robot_y = get_new_pos(robot_x, robot_y, data[index + 1])
        counter[(santa_x, santa_y)] += 1
        counter[(robot_x, robot_y)] += 1
    return len(counter.keys())
