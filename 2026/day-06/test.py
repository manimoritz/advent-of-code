import unittest

from data import (
    EXAMPLES_PART_ONE,
    EXAMPLES_PART_TWO,
    INPUT,
    SOLUTION_PART_ONE,
    SOLUTION_PART_TWO,
)
from main import part_one, part_two


class TestAOC(unittest.TestCase):
    def test_part_one(self) -> None:
        for ex_in, ex_out in EXAMPLES_PART_ONE:
            self.assertEqual(part_one(ex_in), ex_out)
        self.assertEqual(part_one(INPUT), SOLUTION_PART_ONE)

    def test_part_two(self) -> None:
        for ex_in, ex_out in EXAMPLES_PART_TWO:
            self.assertEqual(
                part_two(ex_in, 7, [1, 2, 3], [(11, 20), (10, 22), (12, 20)]),
                ex_out,
            )
        self.assertEqual(
            part_two(INPUT, 2026, [1, 2, 3], [(47, 30), (29, 59), (56, 35)]),
            SOLUTION_PART_TWO,
        )


if __name__ == "__main__":
    unittest.main()
