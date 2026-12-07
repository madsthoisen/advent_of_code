import networkx as nx
import z3


with open("input") as f:
    lines = [line.strip().split('-') for line in f]

G = nx.Graph()
edges = [(a, b) for a, bs in lines for b in bs.split(',')]
G.add_edges_from(edges)
corners = [node for node in G.nodes if G.degree(node) == 2]
for node in G.nodes:
    if len({nx.shortest_path_length(G, node, corner) for corner in corners}) == 1:
        print(node)
        break

# part II



