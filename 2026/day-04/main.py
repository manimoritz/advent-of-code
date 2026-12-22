from data import INPUT


def is_repeating(prefix: str, suffix: str) -> bool:
    seq = list(prefix)
    period = len(seq)
    for i in range(len(suffix)):
        if seq[i % period] == "?":
            seq[i % period] = suffix[i]
        if suffix[i] not in (seq[i % period], "?"):
            return False
    return True


def get_min_instr_count(barcode: str) -> int:
    for i in range(1, len(barcode)):
        if is_repeating(barcode[:i], barcode[i:]):
            return i

    return len(barcode)


def part_one(input: list[str]) -> int:
    return sum([get_min_instr_count(x) for x in input])


def part_two(input: list[str]) -> int:
    return get_min_instr_count("".join(input))


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
