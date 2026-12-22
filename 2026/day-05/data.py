import os

DATA_DIR = "data"
INPUT_FILE = os.path.join(DATA_DIR, "input.txt")
SOLUTION_FILE = os.path.join(DATA_DIR, "solutions.txt")
EXAMPLES_PART_ONE_FILE = os.path.join(DATA_DIR, "examples_part_one.txt")
EXAMPLES_PART_TWO_FILE = os.path.join(DATA_DIR, "examples_part_two.txt")


def read_input(filename: str) -> list[str]:
    with open(filename) as f:
        return f.read().splitlines()[0].split()


def read_solution(filename: str) -> tuple[int, int]:
    with open(filename) as f:
        ls = f.readlines()
        assert len(ls) == 2
        return int(ls[0]), int(ls[1])


def read_examples(filename: str) -> list[tuple[list[str], int]]:
    is_input = True
    examples = []
    input = []
    with open(filename) as f:
        for l in f.read().splitlines():
            if not l:
                is_input = not is_input
            elif is_input:
                input = l.split()
            else:
                examples.append((input.copy(), int(l)))
                input.clear()
    return examples


INPUT = read_input(INPUT_FILE)
SOLUTION_PART_ONE, SOLUTION_PART_TWO = read_solution(SOLUTION_FILE)
EXAMPLES_PART_ONE = read_examples(EXAMPLES_PART_ONE_FILE)
EXAMPLES_PART_TWO = read_examples(EXAMPLES_PART_TWO_FILE)
