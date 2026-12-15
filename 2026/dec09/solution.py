with open("input") as f:
    grid = [line.strip() for line in f]

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

l, r, u, d = (0, -1), (0, 1), (-1, 0), (1, 0)
connect = {'#': set(), '|': {u, d}, '-': {l, r}, '7': {l, d}, 'F': {r, d}, 'L': {u, r}, 'J': {u, l}, '.': {l, r, u, d}}
gg = {(r, c): {add((r, c), y) for y in connect[grid[r][c]]} for r in range(len(grid)) for c in range(len(grid[0]))}

def fix_grid(gg, part2=False):
    while True:
        old_gg = gg.copy()
        for p, old_val in gg.items():
            gg[p] = {q for q in old_val if q in gg and p in gg[q]}
            fixed_connecting = {q for q in gg[p] if len(gg[q]) == 2}
            if len(fixed_connecting) == 2:
                gg[p] = fixed_connecting
            if part2:
                if len(fixed_connecting) == 1:
                    x, y = p, list(fixed_connecting)[0]
                    while len(gg[y]) == 2:
                        x, y = y, list(gg[y] - {x})[0]
                    gg[p] -= {y}
        if gg == old_gg:
            break
    return gg


def time(grid):
    add = 0
    for p in grid:
        if len(grid[p]) == 2:
            dd = {(r - p[0], c - p[1]) for (r, c) in grid[p]}
            tt = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
            tt = {tuple(sorted(connect[k])): v for k, v in tt.items()}
            add += tt[tuple(sorted(dd))] * (1 + p[0] + 1000 * p[1])
    return add

# part I
gg = fix_grid(gg)
print(time(gg))

# part II
gg = fix_grid(gg, True)
print(time(gg))
