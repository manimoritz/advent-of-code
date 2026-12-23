def print_matrix(
    mat: list[list[int]],
    o: tuple[int, int] = (0, 0),
    h: int | None = None,
    w: int | None = None,
) -> None:
    if h is None:
        h = len(mat) - o[1]
    if w is None:
        w = len(mat[0]) - o[0]

    mat_s = [[str(mat[o[0] + i][o[1] + j]) for j in range(h)] for i in range(w)]
    max_num_len = max(len(x) for row_s in mat_s for x in row_s)

    for j in range(h):
        for i in range(w):
            x = mat_s[i][j]
            mat_s[i][j] = " " * (max_num_len - len(x)) + x

    print("\n")
    for j in range(h):
        print("[ " + " | ".join(mat_s[i][j] for i in range(w)) + " ]")


def adj_to_mat(adj: dict[int, set[int]], o: int, size: int) -> list[list[int]]:
    mat = [[-1] * size for _ in range(size)]
    mat[0][0] = o
    mat[0][1], mat[1][0] = adj[o]

    for j in range(size):
        tl, t, l = mat[0][j], mat[1][j], mat[0][j + 1]
        v = adj[t].intersection(adj[l]).difference({tl}).pop()
        mat[1][j + 1] = v
        if j == size - 2:
            break
        mat[0][j + 2] = adj[l].difference({tl, v}).pop()

    for i in range(1, size - 1):
        mat[i + 1][0] = adj[mat[i][0]].difference({mat[i - 1][0], mat[i][1]}).pop()

        for j in range(size - 1):
            tl, t, l = mat[i][j], mat[i + 1][j], mat[i][j + 1]
            v = adj[t].intersection(adj[l]).difference({tl}).pop()
            mat[i + 1][j + 1] = v
            if j == size - 2:
                break
    return mat
