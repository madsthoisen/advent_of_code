import networkx as nx

from z3 import Int, Solver, Abs


with open("input") as f:
    lines = [line.strip().split('-') for line in f]

G = nx.Graph()
G.add_edges_from((a, b) for a, bs in lines for b in bs.split(','))

# part I
corners = [node for node in G.nodes if G.degree(node) == 2]
for node in G.nodes:
    if len({nx.shortest_path_length(G, node, corner) for corner in corners}) == 1:
        print(node)
        break

# part II
s = Solver()
vars = {node: (Int(f"node_{node}_x"), Int(f"node_{node}_y")) for node in G.nodes}
locked = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
nn = '2026'

for n in corners + [nn]:
    for m, (x, y) in locked.items():
        s.add(vars[m][0] == x)
        s.add(vars[m][1] == y)
        s.add(Abs(vars[n][0] - x) + Abs(vars[n][1] - y) == nx.shortest_path_length(G, n, m))

result = s.check()
m = s.model()
print(f"{m[vars[str(nn)][0]].as_long()},{m[vars[str(nn)][1]].as_long()}")
