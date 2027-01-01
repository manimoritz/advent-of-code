import heapq

from data import INPUT

type Point = tuple[int, int]
type Group = tuple[Point, ...]
INF = 9999999999


def parse_regions(input: list[str]) -> list[list[str]]:
    regs = []
    reg = []
    for l in input:
        if l:
            reg.append(l)
            continue
        regs.append(reg.copy())
        reg.clear()
    regs.append(reg.copy())
    return regs


def as_grid(input: list[str]) -> list[list[str]]:
    w = len(input)
    h = len(input[0])

    grid = [["" for _ in range(w)] for _ in range(h)]
    for i in range(w):
        for j in range(h):
            grid[j][i] = input[i][j]
    return grid


def find_symbol(grid: list[list[str]], sym: str) -> list[tuple[int, int]]:
    w = len(grid)
    h = len(grid[0])

    srcs = []
    for i in range(w):
        for j in range(h):
            if grid[i][j] == sym:
                srcs.append((i, j))
    return srcs


def adj(u: tuple[int, int], grid: list[list[str]]) -> list[tuple[int, int]]:
    w = len(grid)
    h = len(grid[0])

    nbs = []
    for dir in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        i, j = u[0] + dir[0], u[1] + dir[1]
        if i < 0 or i >= w or j < 0 or j >= h:
            continue
        if grid[i][j] == "#":
            continue
        nbs.append((i, j))
    return nbs


def dijkstra(src: tuple[int, int], grid: list[list[str]]) -> dict[tuple[int, int], int]:
    dist = {(i, j): INF for i in range(len(grid)) for j in range(len(grid[0]))}
    dist[src] = 0
    q = [src]
    while q:
        u = q.pop()
        for v in adj(u, grid):
            if dist[v] > dist[u] + 1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def reconstruct_path(parent: dict[Group, Group], v: Group) -> list[Group]:
    path = [v]
    while v in parent:
        v = parent[v]
        path.append(v)
    return path[::-1]


def a_star(
    s: Group, t: Group, grid: list[list[str]], dist: list[dict[Point, int]]
) -> int:
    def make_step(u: Point, dir: Point) -> Point:
        i, j = u[0] + dir[0], u[1] + dir[1]
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
            return u
        if grid[i][j] == "#":
            return u
        return (i, j)

    h = lambda l: max(dist[i][x] for i, x in enumerate(l))

    pq = [(h(s), s)]
    heapq.heapify(pq)

    parent = {}

    g = {s: 0}
    f = {s: h(s)}

    best = INF
    while pq:
        prio, u = heapq.heappop(pq)
        if prio >= best or g[u] >= best:
            continue
        if u == t:
            best = min(best, len(reconstruct_path(parent, u)) - 1)
            continue
        for dir in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            v = tuple(make_step(x, dir) for x in u)
            if g.get(v, INF) > g[u] + 1:
                g[v] = g[u] + 1
                f[v] = g[v] + h(v)
                parent[v] = u
                heapq.heappush(pq, (f[v], v))
    return best


def part_one(input: list[str]) -> str:
    res = 1
    for reg in parse_regions(input):
        grid = as_grid(reg)
        srcs = find_symbol(grid, "@")
        snks = find_symbol(grid, "S")
        res *= sum(min(dijkstra(t, grid)[s] for s in srcs) for t in snks)
    return str(res)


def part_two(input: list[str]) -> str:
    res = 1
    for reg in parse_regions(input):
        grid = as_grid(reg)
        srcs = tuple(find_symbol(grid, "@"))
        snks = tuple(find_symbol(grid, "S"))
        dist = [dijkstra(t, grid) for t in snks]
        res *= a_star(srcs, snks, grid, dist)
    return str(res)


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
