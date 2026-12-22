def read_input(filename: str) -> list[str]:
    with open(filename) as f:
        return [l for l in f]


def read_output(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(l) for l in f]


SOLUTIONS = read_output("data/solutions.txt")


def init_examples(part: str, n: int = 1) -> list[tuple[list[str], int]]:
    base = 2 if part == "part_one" else 2 + n
    examples = []
    for i in range(n):
        input = read_input(f"data/example_{part}_input_{i}.txt")
        examples.append((input, SOLUTIONS[base + i]))
    return examples


def init() -> tuple[list[str], int, int]:
    return read_input("data/input.txt"), SOLUTIONS[0], SOLUTIONS[1]
