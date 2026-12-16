import networkx as nx

from heapq import heappop, heappush

with open("input") as f:
    blocks = [b.split() for b in f.read().split("\n\n")]

lrud = [(0, -1), (0, 1), (-1, 0), (1, 0)]
ava = {'.', '@', 'S'}
part1, part2 = 1, 1
for blno, block in enumerate(blocks):
    G = nx.Graph()
    h, w = len(block), len(block[0])
    starts, goals = tuple(), tuple()
    for r in range(h):
        for c in range(w):
            val = block[r][c]
            if val == '@':
                starts += ((r, c),)
            if val == 'S':
                goals += ((r, c),)
            if val in ava:
                for dr, dc in lrud:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < h and 0 <= nc < w and block[nr][nc] in ava:
                        G.add_edge((r, c), (nr, nc))

    lengths = {(start, goal): length for goal in goals for start, length in nx.single_source_shortest_path_length(G, goal).items()}
    part1 *= sum(lengths[(start, goal)] for start in starts for goal in goals if (start, goal) in lengths)

    def dist(_pos, _goals):
        return [lengths[(x, y), (gx, gy)] for (x, y), (gx, gy) in zip(_pos, _goals)]

    q = [(sum(dist(starts, goals)), 0, starts)]
    visited = {starts: 0}
    sol = 99999
    while q:
        _, i, pos = heappop(q)
        max_dist = max(dist(pos, goals))
        if i + max_dist >= sol:
            continue
        if max_dist == 0:
            sol = min(sol, i)
        for (dr, dc) in lrud:
            np = tuple([(r, c) if block[r + dr][c + dc] == "#" else (r + dr, c + dc) for r, c in pos])
            if not (np in visited and visited[np] <= i + 1):
                    visited[np] = i + 1
                    heappush(q, (sum(dist(np, goals)), i + 1, np))
    part2 *= sol

# part 1
print(part1)

# part II
print(part2)