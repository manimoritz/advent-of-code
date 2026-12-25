from data import INPUT
from numpy import dtype, float64, ndarray, zeros
from numpy.linalg import lstsq


def solve_sle(
    input: list[str], var_pos: dict[str, int]
) -> ndarray[tuple[int], dtype[float64]]:
    m = len(var_pos)
    coeffs = zeros((2 * m, 2 * m))
    sol = zeros(2 * m)

    for i, l in enumerate(input):
        x, cond = l.split(" is ")
        x_pos = var_pos[x]

        if cond.startswith("between"):
            y, z = cond.removeprefix("between ").split(" and ")
            y_pos = var_pos[y]
            z_pos = var_pos[z]
            coeffs[i][x_pos] = 2
            coeffs[m + i][m + x_pos] = 2
            coeffs[i][y_pos] = -1
            coeffs[m + i][m + y_pos] = -1
            coeffs[i][z_pos] = -1
            coeffs[m + i][m + z_pos] = -1

        elif cond.startswith("at "):
            coeffs[i][x_pos] = 1
            coeffs[m + i][m + x_pos] = 1
            y = list(map(int, cond.removeprefix("at ").split(",")))
            sol[i] = y[0]
            sol[m + i] = y[1]
        else:
            coeffs[i][x_pos] = 1
            coeffs[m + i][m + x_pos] = 1
            cond, y = cond.split(" from ")
            y_pos = var_pos[y]
            coeffs[i][y_pos] = -1
            coeffs[m + i][m + y_pos] = -1
            z = list(map(int, cond.removeprefix("at ").split(",")))
            sol[i] = z[0]
            sol[m + i] = z[1]
    res, _, _, _ = lstsq(coeffs, sol)
    return res


def find_coords(input: list[str], target: str) -> tuple[int, int]:
    var_names = set(filter(str.isupper, " ".join(input).split()))
    var_pos = {k: v for v, k in enumerate(var_names)}
    x = solve_sle(input, var_pos)
    pos = var_pos[target]
    return round(x[pos]), round(x[len(var_pos) + pos])


def part_one(input: list[str]) -> str:
    x, y = find_coords(input, "SHOVEL")
    return f"{x},{y}"


def part_two(input: list[str]) -> str:
    x, y = find_coords(input, "X")
    return f"{x},{y}"


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
