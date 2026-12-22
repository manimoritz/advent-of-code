from data import INPUT


def transform(num: int, btn: str) -> int:
    btn = btn.strip("[]")
    if "*" in btn:
        return num * int(btn.strip("*"))
    if "/" in btn:
        return num // int(btn.strip("/"))
    if "->" in btn:
        args = btn.split("->")
        return int(str(num).replace(args[0], args[1]))
    if "oct" in btn:
        return int(oct(num)[2:])
    if "bksp" in btn:
        return num // 10
    return int(str(num) + btn)


def calc_possibilities(
    nums: set[int], btns: list[str], limit: int | None = None
) -> set[int]:
    possibilities = set()
    for n in nums:
        for b in btns:
            new_n = transform(n, b)
            if limit is None or len(str(new_n)) <= limit:
                possibilities.add(new_n)
    return possibilities


def sum_unique_nums(
    input: list[str], seq_len: int | None = None, limit: int | None = None
) -> int:
    if seq_len is None:
        seq_len = -1

    unique_nums = {0}
    new_nums = {0}
    while len(new_nums):
        new_nums = calc_possibilities(new_nums, input, limit)

        new_nums = new_nums.difference(unique_nums)
        unique_nums = unique_nums.union(new_nums)

        seq_len -= 1
        if seq_len == 0:
            break
    return sum(unique_nums)


def part_one(input: list[str]) -> int:
    return sum_unique_nums(input, seq_len=3)


def part_two(input: list[str]) -> int:
    return sum_unique_nums(input, limit=4)


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
