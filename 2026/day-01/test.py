from data import init, init_example
from main import part_one, part_two


def test_part_one():
    ex_in, ex_out, _ = init_example()
    input, output, _ = init()
    assert part_one(ex_in) == ex_out
    assert part_one(input) == output


def test_part_two():
    ex_in, _, ex_out = init_example()
    input, _, output = init()
    assert part_two(ex_in) == ex_out
    assert part_two(input) == output


def main() -> None:
    test_part_one()
    test_part_two()

    print("Passed all Tests")


if __name__ == "__main__":
    main()
