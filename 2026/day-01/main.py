from data import init


def sort_by_occurrence(input: list[int]) -> list[int]:
    unique_values = set(input)
    occurrence_by_val = [(v, input.count(v)) for v in unique_values]
    occurrence_by_val.sort(key=lambda occ: occ[1])

    return [v for v, _ in occurrence_by_val]


def mul_sequence(seq: list[int]) -> int:
    result = 1
    for v in seq:
        result *= v

    return result


def part_one(input: list[int]) -> int:
    return mul_sequence(sort_by_occurrence(input)[-3:])


def part_two(input: list[int]) -> int:
    return mul_sequence(sort_by_occurrence(input)[:3])


def main() -> None:
    input, _, _ = init()

    print("Result of Part 1:")
    print(part_one(input))

    print("Result of Part 2:")
    print(part_two(input))


if __name__ == "__main__":
    main()
