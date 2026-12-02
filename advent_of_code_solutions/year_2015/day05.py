from advent_of_code_py import submit

VOWELS = {"a", "e", "i", "o", "u"}


@submit(2015, 5, 1)
def part_1(data: str) -> int:
    nice_count = 0
    for potential in data.splitlines():
        vowels = 0
        final_letter = potential[-1]
        if final_letter in VOWELS:
            vowels += 1
        twice_in_row = False
        bad = False
        for index in range(len(potential) - 1):
            first, second = potential[index], potential[index + 1]
            if first == second:
                twice_in_row = True
            if f"{first}{second}" in {"ab", "cd", "pq", "xy"}:
                bad = True
                break
            if first in VOWELS:
                vowels += 1
        if not bad and twice_in_row and vowels >= 3:
            nice_count += 1
    return nice_count


@submit(2015, 5, 2)
def part_2(data: str) -> int:
    nice_count = 0
    for potential in data.splitlines():
        group_last_position = {}
        has_repeats = False
        has_one_letter_between = False
        range_val = len(potential) - 2
        for index in range(range_val):
            if has_one_letter_between and has_repeats:
                break
            first, second, third = (
                potential[index],
                potential[index + 1],
                potential[index + 2],
            )
            if first == third and second != first:
                has_one_letter_between = True
            pair = f"{first}{second}"
            if pair in group_last_position and group_last_position[pair] + 1 < index:
                has_repeats = True
            group_last_position[pair] = index
        final_pair = f"{potential[-2]}{potential[-1]}"
        if (
            final_pair in group_last_position
            and group_last_position[final_pair] < len(potential) - 3
        ):
            has_repeats = True
        if has_one_letter_between and has_repeats:
            nice_count += 1
    return nice_count
