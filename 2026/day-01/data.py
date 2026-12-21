def read_input(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(l) for l in f]


def read_output(filename: str) -> tuple[int, int, int, int]:
    with open(filename) as f:
        ls = [int(l) for l in f]
        return ls[0], ls[1], ls[2], ls[3]


SOLUTIONS = read_output("data/solutions.txt")


def init_example() -> tuple[list[int], int, int]:
    return read_input("data/example_input.txt"), SOLUTIONS[0], SOLUTIONS[2]


def init() -> tuple[list[int], int, int]:
    return read_input("data/input.txt"), SOLUTIONS[1], SOLUTIONS[3]
