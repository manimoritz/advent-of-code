from data import INPUT

type Interval = tuple[int, int]
INF = 9999999999


def accumulate(acc: int, instr: list[str]) -> int:
    if instr[2] == "acc":
        return acc + int(instr[4])
    return int(instr[2]) - acc


def decumulate(acc: int, instr: list[str]) -> int:
    if instr[2] == "acc":
        return acc - int(instr[4])
    return -(acc - int(instr[2]))


def execute_instructions(acc: int, input: list[str]) -> int:
    for l in input:
        instr = l.split()
        if len(instr) > 5:
            if instr[-2] == "<" and not acc < int(instr[-1]):
                continue
            if instr[-2] == ">" and not acc > int(instr[-1]):
                continue
        acc = accumulate(acc, instr)
    return acc


def consolidate(ranges: list[Interval]) -> list[Interval]:
    ranges.sort(key=lambda x: x[0])
    conmin, conmax = ranges[0]
    consolidated = []

    for curmin, curmax in ranges[1:]:
        if curmin > conmax + 1:
            consolidated.append((conmin, conmax))
            conmin = curmin
        conmax = curmax
    return consolidated + [(conmin, conmax)]


def reverse_engineer(target: int, input: list[str]) -> list[Interval]:
    next_q = [(target, target)]
    for l in reversed(input):
        curr_q = consolidate(next_q)
        next_q = []
        instr = l.split()

        if len(instr) == 5:
            for minint, maxint in curr_q:
                tmpmin = decumulate(minint, instr)
                tmpmax = decumulate(maxint, instr)
                if tmpmin > tmpmax:
                    tmpmin, tmpmax = tmpmax, tmpmin
                next_q.append((tmpmin, tmpmax))
            continue

        limit = int(instr[-1])
        comp = instr[-2]
        while curr_q:
            minint, maxint = curr_q.pop()
            tmpmin = decumulate(minint, instr)
            tmpmax = decumulate(maxint, instr)
            if tmpmin > tmpmax:
                tmpmin, tmpmax = tmpmax, tmpmin

            # Statement is executed.
            if comp == "<" and tmpmin < limit:
                next_q.append((tmpmin, min(tmpmax, limit - 1)))
            if comp == ">" and tmpmax > limit:
                next_q.append((max(tmpmin, limit + 1), tmpmax))

            # Statement is not executed.
            if comp == "<" and maxint >= limit:
                next_q.append((max(minint, limit), maxint))
            if comp == ">" and minint <= limit:
                next_q.append((minint, min(maxint, limit)))

    return consolidate(next_q)


def part_one(input: list[str]) -> str:
    return str(execute_instructions(2026, input))


def part_two(input: list[str]) -> str:
    intervals = reverse_engineer(2026, input)
    res = sum(abs(maxint - minint) + 1 for minint, maxint in intervals)
    return str(res)


def main() -> None:
    print("\nResult of Part 1:")
    print(part_one(INPUT))

    print("\nResult of Part 2:")
    print(part_two(INPUT))


if __name__ == "__main__":
    main()
