from copy import deepcopy

from data import INPUT


def make_grid(input: list[str]) -> list[list[str]]:
    w = len(input)
    h = len(input[0])

    grid = [["" for _ in range(w)] for _ in range(h)]
    for i in range(w):
        for j in range(h):
            grid[j][i] = input[i][j]
    return grid


def get_candidates(grid: list[list[str]], i: int, j: int) -> set[str]:
    w, h = len(grid), len(grid[0])
    candidates = {"F", "L", "7", "J", "-", "|"}

    if i == 0 or grid[i - 1][j] in {"#", "7", "J", "|"}:
        candidates.difference_update({"7", "J", "-"})
    elif grid[i - 1][j] in {"F", "L", "-"}:
        candidates.intersection_update({"7", "J", "-"})
    if i == w - 1 or grid[i + 1][j] in {"#", "F", "L", "|"}:
        candidates.difference_update({"F", "L", "-"})
    elif grid[i + 1][j] in {"7", "J", "-"}:
        candidates.intersection_update({"F", "L", "-"})
    if j == 0 or grid[i][j - 1] in {"#", "L", "J", "-"}:
        candidates.difference_update({"L", "J", "|"})
    elif grid[i][j - 1] in {"F", "7", "|"}:
        candidates.intersection_update({"L", "J", "|"})
    if j == h - 1 or grid[i][j + 1] in {"#", "F", "7", "-"}:
        candidates.difference_update({"F", "7", "|"})
    elif grid[i][j + 1] in {"L", "J", "|"}:
        candidates.intersection_update({"F", "7", "|"})

    return candidates


def fill_in_blanks(grid: list[list[str]]) -> tuple[list[list[str]], bool]:
    changes = False
    w, h = len(grid), len(grid[0])
    for i in range(w):
        for j in range(h):
            if grid[i][j] != ".":
                continue
            if len(cs := get_candidates(grid, i, j)) == 1:
                grid[i][j] = cs.pop()
                changes = True

    return grid, changes


def deterministic_completion(grid: list[list[str]]) -> list[list[str]]:
    changes = True
    while changes:
        grid, changes = fill_in_blanks(grid)
    return grid


def get_char_print_time(char: str) -> int:
    match char:
        case "|":
            res = 2
        case "-":
            res = 3
        case "F":
            res = 5
        case "7":
            res = 7
        case "L":
            res = 11
        case "J":
            res = 13
        case _:
            raise ValueError("Char is not assigned a time value")
    return res


def get_print_time(grid: list[list[str]]) -> int:
    res = 0
    w, h = len(grid), len(grid[0])
    for i in range(w):
        for j in range(h):
            char = grid[i][j]
            if char in {"#", "."}:
                continue
            v = get_char_print_time(char)
            res += v * (1 + j + 1000 * i)
    return res


def is_complete(grid: list[list[str]]) -> bool:
    w, h = len(grid), len(grid[0])
    for i in range(w):
        for j in range(h):
            if grid[i][j] == ".":
                return False
    return True


def is_single_loop(
    grid: list[list[str]], target: tuple[int, int], num_obst: int
) -> bool:
    w, h = len(grid), len(grid[0])
    x, y = target[0], target[1]
    current = grid[x][y]
    movement = ""

    for _ in range(w * h - num_obst - 1):
        match current:
            case "|":
                if movement == "down":
                    y += 1
                else:
                    movement = "up"
                    y -= 1
            case "-":
                if movement == "right":
                    x += 1
                else:
                    movement = "left"
                    x -= 1
            case "F":
                if movement == "up":
                    movement = "right"
                    x += 1
                else:
                    movement = "down"
                    y += 1
            case "7":
                if movement == "up":
                    movement = "left"
                    x -= 1
                else:
                    movement = "down"
                    y += 1
            case "L":
                if movement == "down":
                    movement = "right"
                    x += 1
                else:
                    movement = "up"
                    y -= 1
            case "J":
                if movement == "down":
                    movement = "left"
                    x -= 1
                else:
                    movement = "up"
                    y -= 1

        if x == target[0] and y == target[1]:
            return False
        current = grid[x][y]
    return True


def has_multiple_loops(grid: list[list[str]], num_obst: int) -> bool:
    w, h = len(grid), len(grid[0])
    visited = [[False for _ in range(w)] for _ in range(h)]
    for i in range(w):
        for j in range(h):
            if grid[i][j] in {"#", "."}:
                continue
            if visited[i][j]:
                continue
            x, y = i, j
            current = grid[x][y]
            movement = ""

            for _ in range(w * h - num_obst - 2):
                visited[x][y] = True

                match current:
                    case ".":
                        continue
                    case "|":
                        if movement == "down":
                            y += 1
                        else:
                            movement = "up"
                            y -= 1
                    case "-":
                        if movement == "right":
                            x += 1
                        else:
                            movement = "left"
                            x -= 1
                    case "F":
                        if movement == "up":
                            movement = "right"
                            x += 1
                        else:
                            movement = "down"
                            y += 1
                    case "7":
                        if movement == "up":
                            movement = "left"
                            x -= 1
                        else:
                            movement = "down"
                            y += 1
                    case "L":
                        if movement == "down":
                            movement = "right"
                            x += 1
                        else:
                            movement = "up"
                            y -= 1
                    case "J":
                        if movement == "down":
                            movement = "left"
                            x -= 1
                        else:
                            movement = "up"
                            y -= 1

                if x == i and y == j:
                    return True
                current = grid[x][y]
    return False


def bruteforce(grid: list[list[str]], num_obst: int) -> list[list[str]]:
    if is_complete(grid):
        return grid

    w, h = len(grid), len(grid[0])
    for i in range(w):
        for j in range(h):
            if grid[i][j] != ".":
                continue
            for c in get_candidates(grid, i, j):
                try_grid = deepcopy(grid)
                try_grid[i][j] = c
                try_grid = deterministic_completion(try_grid)
                if has_multiple_loops(try_grid, num_obst):
                    continue
                try:
                    try_grid = bruteforce(try_grid, num_obst)
                except ValueError:
                    continue
                if is_complete(try_grid) and is_single_loop(try_grid, (i, j), num_obst):
                    return try_grid
            raise ValueError("No solution possible with this grid")
    raise ValueError("No solution possible with this grid")


def part_one(input: list[str]) -> str:
    grid = deterministic_completion(make_grid(input))
    return str(get_print_time(grid))


def part_two(input: list[str]) -> str:
    grid = make_grid(input)
    changes = True
    while changes:
        grid, changes = fill_in_blanks(grid)

    w, h = len(grid), len(grid[0])
    num_obst = 0
    for i in range(w):
        for j in range(h):
            if grid[i][j] == "#":
                num_obst += 1

    grid = bruteforce(grid, num_obst)
    return str(get_print_time(grid))


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
