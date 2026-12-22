from data import init, init_examples
from main import part_one, part_two


def test_part_one() -> None:
    for ex_in, ex_out in init_examples("part_one", 4):
        assert part_one(ex_in) == ex_out
    input, output, _ = init()
    assert part_one(input) == output


def test_part_two() -> None:
    for ex_in, ex_out in init_examples("part_two", 4):
        assert part_two(ex_in) == ex_out
    input, _, output = init()
    assert part_two(input) == output


def main() -> None:
    test_part_one()
    test_part_two()

    print("\nPassed all Tests")


if __name__ == "__main__":
    main()
