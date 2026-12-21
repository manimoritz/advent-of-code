from data import init


def encode_chars(s: str) -> list[int]:
    l = []
    for c in s:
        i = -1
        match c:
            case "r":
                i = 6
            case "o":
                i = 1
            case "y":
                i = 2
            case "g":
                i = 3
            case "b":
                i = 4
            case "v":
                i = 5
        l.append(i)
    return l


def modulo(a: int, m: int) -> int:
    b = a % m
    if b <= 0:
        b = m - b
    return b


def part_one(input: str) -> int:
    pos = 0
    for instr in encode_chars(input):
        pos += modulo(instr - pos, 6)
    return pos


def part_two(input: str) -> int:
    pos = 0
    for instr in sorted(encode_chars(input), reverse=True):
        pos += modulo(instr - pos, 6)
    return pos


def main() -> None:
    input, _, _ = init()

    print("\nResult of Part 1:")
    print(part_one(input))

    print("\nResult of Part 2:")
    print(part_two(input))


if __name__ == "__main__":
    main()
