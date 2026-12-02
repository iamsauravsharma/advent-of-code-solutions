from advent_of_code_py import Initializer, advent_runner


@advent_runner
def main() -> Initializer:
    # every solve/submit function in this package is registered as <year>-<day>-<part>
    return Initializer.from_package("advent_of_code_solutions")
