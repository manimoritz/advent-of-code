from data import INPUT


def parse_input(input: list[str]) -> tuple[str, int, int]:
    seed = input[0].removeprefix("Seed: ")
    start = int(input[1].removeprefix("Password start: "))
    length = int(input[2].removeprefix("Password length: "))
    return seed, start, length


def get_iter_num(idx: int, pw_len: int) -> int:
    i = 0
    while idx >= pw_len:
        i += 1
        pw_len += i
    return i


def get_idx_in_last_iter(idx: int, seed_len: int, iter_num: int) -> int:
    last_iter_pw_len = seed_len + sum(range(iter_num))
    rel_idx = idx - last_iter_pw_len
    return 2 * (iter_num - 1) - rel_idx


def get_letter(seed: str, idx: int) -> str:
    if idx < len(seed):
        return seed[idx]

    seed_len = len(seed)
    while idx >= seed_len:
        iter_num = get_iter_num(idx, seed_len)
        idx = get_idx_in_last_iter(idx, seed_len, iter_num)
    return seed[idx]


def get_pass(seed: str, start: int, length: int) -> str:
    pw = ""
    for i in range(start, start + length):
        pw += get_letter(seed, i - 1)
    return pw


def part_one(input: list[str]) -> str:
    seed, start, length = parse_input(input)
    return get_pass(seed, start, length)


def part_two(input: list[str]) -> str:
    seed, start, length = parse_input(input)
    start += 100000000000000
    return get_pass(seed, start, length)


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
