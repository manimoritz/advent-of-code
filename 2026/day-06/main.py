from data import INPUT


def construct_graph(input: list[str]) -> dict[int, set[int]]:
    adj = {}
    for l in input:
        id_str, nbs = l.split("-")
        id = int(id_str)
        if adj.get(id) is None:
            adj[id] = set()
        for nb in map(int, nbs.split(",")):
            if adj.get(nb) is None:
                adj[nb] = set()

            adj[id].add(nb)
            adj[nb].add(id)
    return adj


def dijkstra(src: int, adj: dict[int, set[int]]) -> dict[int, int]:
    dist = {v: 9999999999 for v in adj}
    dist[src] = 0
    q = [src]
    while q:
        v = q.pop()
        for u in adj[v]:
            if dist[u] > dist[v] + 1:
                dist[u] = dist[v] + 1
                q.append(u)
    return dist


def as_grid(adj: dict[int, set[int]], o: int) -> list[list[int]]:
    mat = []
    mat.append([o])
    l, t = adj[o]
    mat[0].append(l)
    mat.append([t])

    j = 0
    while True:
        tl, t, l = mat[0][j], mat[1][j], mat[0][j + 1]
        v = adj[t].intersection(adj[l]).difference({tl}).pop()
        mat[1].append(v)
        bl = adj[l].difference({tl, v})
        if bl:
            mat[0].append(bl.pop())
            j += 1
        else:
            break
    h = j + 1

    i = 1
    while True:
        mat.append([adj[mat[i][0]].difference({mat[i - 1][0], mat[i][1]}).pop()])

        for j in range(h):
            tl, t, l = mat[i][j], mat[i + 1][j], mat[i][j + 1]
            v = adj[t].intersection(adj[l]).difference({tl}).pop()
            mat[i + 1].append(v)

        if i == h - 1:
            break
        i += 1

    return mat


def find_vals(mat: list[list[int]], vals: list[int]) -> dict[int, tuple[int, int]]:
    idxs = {}
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            if mat[i][j] in vals:
                idxs[mat[i][j]] = (i, j)
    return idxs


def part_one(input: list[str]) -> str:
    adj = construct_graph(input)
    corners = [k for k, v in adj.items() if len(v) == 2]
    d1, d2, d3, d4 = [dijkstra(c, adj) for c in corners]
    for id in d1:
        if d1[id] == d2[id] and d2[id] == d3[id] and d3[id] == d4[id]:
            return str(id)
    raise ValueError("Grid has no perfect center.")


def part_two(
    input: list[str],
    ptd: int,  # point to determine
    ap_ids: list[int],  # ids of anker points
    taps: list[tuple[int, int]],  # anker points in correct rotation
) -> str:
    adj = construct_graph(input)
    corner = [k for k, v in adj.items() if len(v) == 2].pop()
    mat = as_grid(adj, corner)
    aps = find_vals(mat, ap_ids + [ptd])

    candidates = {id: [] for id in ap_ids}
    for i, id in enumerate(ap_ids):
        x, y = taps[i]
        dx, dy = aps[ptd][1] - aps[id][1], aps[ptd][0] - aps[id][0]

        candidates[id].append((x + dx, y + dy))
        candidates[id].append((x + dx, y - dy))
        candidates[id].append((x - dx, y + dy))
        candidates[id].append((x - dx, y - dy))

        candidates[id].append((x + dy, y + dx))
        candidates[id].append((x + dy, y - dx))
        candidates[id].append((x - dy, y + dx))
        candidates[id].append((x - dy, y - dx))

    for tup in candidates[ap_ids[0]]:
        if tup in candidates[1] and tup in candidates[2]:
            return f"{tup[0]},{tup[1]}"

    raise ValueError("There is no valid rotation for this value")


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT, 2026, [1, 2, 3], [(47, 30), (29, 59), (56, 35)]))


if __name__ == "__main__":
    main()
