import os

DATA_DIR = "data"
INPUT_FILE = os.path.join(DATA_DIR, "input.txt")
SOLUTION_FILE = os.path.join(DATA_DIR, "solutions.txt")
EXAMPLES_PART_ONE_FILE = os.path.join(DATA_DIR, "examples_part_one.txt")
EXAMPLES_PART_TWO_FILE = os.path.join(DATA_DIR, "examples_part_two.txt")


def read_input(filename: str) -> list[str]:
    with open(filename) as f:
        return f.read().splitlines()


def read_solution(filename: str) -> tuple[str, str]:
    with open(filename) as f:
        fst, snd = f.read().splitlines()
        return fst, snd


def read_examples(filename: str) -> list[tuple[list[str], str]]:
    is_input = True
    examples = []
    input = []
    with open(filename) as f:
        for l in f.read().splitlines():
            if l == "INPUT":
                is_input = True
            elif l == "SOLUTION":
                is_input = False
            elif is_input:
                input.append(l)
            else:
                examples.append((input.copy(), l))
                input.clear()
    return examples


INPUT = read_input(INPUT_FILE)
SOLUTION_PART_ONE, SOLUTION_PART_TWO = read_solution(SOLUTION_FILE)
EXAMPLES_PART_ONE = read_examples(EXAMPLES_PART_ONE_FILE)
EXAMPLES_PART_TWO = read_examples(EXAMPLES_PART_TWO_FILE)
