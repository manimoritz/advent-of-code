from data import init


def get_tree_idxs_from_row(row: str) -> list[int]:
    return [j for j, c in enumerate(row) if c == "#"] 


def get_tree_idxs(forest: list[str]) -> list[tuple[int, int]]:
    idxs = []
    for i in range(len(forest)):
        idxs.extend([(i, j) for j in get_tree_idxs_from_row(forest[i])])
    return idxs


def count_squares_from_idx(
    starting_points: list[tuple[int, int]],
    bottom_left_corner: tuple[int, int],
    forest: list[str],
) -> int:
    squares = 0
    bl_x, bl_y = bottom_left_corner
    for tl_x, tl_y in starting_points:
        if tl_x > bl_x:
            continue
        dist_x, dist_y = bl_x - tl_x, bl_y - tl_y
        tr_x, tr_y = tl_x + dist_y, tl_y - dist_x
        br_x, br_y = bl_x + dist_y, bl_y - dist_x

        if tl_y >= bl_y or tr_y >= br_y:
            continue

        if max(br_x, br_y) >= len(forest) or min(tr_x, tr_y) < 0:
            continue

        if forest[tr_x][tr_y] == "#" and forest[br_x][br_y] == "#":
            squares += 1

    return squares


def count_squares(idxs: list[tuple[int, int]], forest: list[str]) -> int:
    squares = 0
    while idxs:
        idx = idxs.pop()
        squares += count_squares_from_idx(idxs, idx, forest)

    return squares


def part_one(input: list[str]) -> int:
    squares = 0
    for i in range(len(input)):
        tree_idxs = [(i, j) for j in get_tree_idxs_from_row(input[i])]
        squares += count_squares(tree_idxs, input)

    return squares


def part_two(input: list[str]) -> int:
    return count_squares(get_tree_idxs(input), input)


def main() -> None:
    input, _, _ = init()

    print("\nResult of Part 1:")
    print(part_one(input))

    print("\nResult of Part 2:")
    print(part_two(input))


if __name__ == "__main__":
    main()
