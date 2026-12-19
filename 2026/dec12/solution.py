import networkx as nx

with open("input") as f:
    blocks = f.read().split('\n\n')

rooms = {}
for i, b in enumerate(blocks):
    if i % 3 == 0:
        room = b[-3]
    if i % 3 == 1:
        recursive = b.split()
    if i % 3 == 2:
        mundane = b.split()
        rooms[room] = (recursive, mundane)

def find_paths(G, h, w, weight):
    bn = [(r, c) for (r, c) in G.nodes if r in {0, h - 1} or c in {0, w - 1}]
    return {(bn[i], bn[j]): nx.shortest_path_length(G, bn[i], bn[j], weight=weight) for i in range(len(bn)) for j in range(i + 1, len(bn)) if bn[i] != bn[j] and nx.has_path(G, bn[i], bn[j])}


lrud = [(0, -1), (0, 1), (-1, 0), (1, 0)]
all_paths = {}
for room, (recursive, mundane) in rooms.items():
    G = nx.Graph()
    h, w = len(mundane), len(mundane[0])
    for r in range(h):
        for c in range(w):
            if mundane[r][c] == '.':
                for dr, dc in lrud:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < h and 0 <= nc < w and mundane[nr][nc] == '.':
                        G.add_edge((r, c), (nr, nc))
    all_paths[room] = find_paths(G, h, w, None)

for i in range(1, 10):
    size = h ** i
    new_all_paths = {}
    for room, (recursive, mundane) in rooms.items():
        new_G = nx.Graph()
        for r in range(h):
            for c in range(w):
                room_rec = recursive[r][c]
                p = all_paths[room_rec]
                for (a, b), l in p.items():
                    na = (a[0] + size * r, a[1] + size * c)
                    nb = (b[0] + size * r, b[1] + size * c)
                    new_G.add_edge(na, nb, weight=l)
        for n in new_G.nodes():
            for (dr, dc) in lrud:
                nn = (n[0] + dr, n[1] + dc)
                if nn in new_G.nodes():
                    new_G.add_edge(n, nn)
        new_all_paths[room] = find_paths(new_G, h*size, w*size, "weight")
    all_paths = new_all_paths
print(sorted(list(all_paths["T"].values()))[0])