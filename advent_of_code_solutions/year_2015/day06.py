from advent_of_code_py import submit


def get_mode_and_cords(instruction: str):
    if instruction.startswith("turn on"):
        instruction = instruction.removeprefix("turn on ")
        mode = 1
    elif instruction.startswith("turn off"):
        instruction = instruction.removeprefix("turn off ")
        mode = -1
    else:
        instruction = instruction.removeprefix("toggle ")
        mode = 0
    first_cord, second_cord = instruction.split(" through ")
    f_x, f_y = first_cord.split(",")
    s_x, s_y = second_cord.split(",")
    return mode, int(f_x), int(f_y), int(s_x), int(s_y)


@submit(2015, 6, 1)
def part_1(data: str) -> int:
    array = [[False] * 1000 for _ in range(1000)]
    for instruction in data.splitlines():
        mode, f_x, f_y, s_x, s_y = get_mode_and_cords(instruction)
        for x_cord in range(f_x, s_x + 1):
            for y_cord in range(f_y, s_y + 1):
                if mode == 1:
                    array[x_cord][y_cord] = True
                if mode == -1:
                    array[x_cord][y_cord] = False
                if mode == 0:
                    array[x_cord][y_cord] = not array[x_cord][y_cord]
    on_count = 0
    for x in range(1000):
        for y in range(1000):
            if array[x][y]:
                on_count += 1
    return on_count


@submit(2015, 6, 2)
def part_2(data: str) -> int:
    array = [[0] * 1000 for _ in range(1000)]
    for instruction in data.splitlines():
        mode, f_x, f_y, s_x, s_y = get_mode_and_cords(instruction)
        for x_cord in range(f_x, s_x + 1):
            for y_cord in range(f_y, s_y + 1):
                if mode == 1:
                    array[x_cord][y_cord] += 1
                if mode == -1 and array[x_cord][y_cord] > 0:
                    array[x_cord][y_cord] -= 1
                if mode == 0:
                    array[x_cord][y_cord] += 2
    brightness = 0
    for x in range(1000):
        for y in range(1000):
            brightness += array[x][y]
    return brightness
