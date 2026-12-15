import networkx as nx

from collections import defaultdict

with open("input") as f:
    blocks = [b.split() for b in f.read().split("\n\n")]

mul = 1
for block in blocks:
    block_dic = defaultdict(lambda: '#')
    for r in range(len(block)):
        for c in range(len(block[0])):
            block_dic[(r, c)] = block[r][c]
    G = nx.Graph()
    lrud = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    ava = {'.', '@', 'S'}
    starts = []
    goals = []
    for p, val in block_dic.items():
        if val in ava:
            for dp in lrud:
                np = (p[0] + dp[0], p[1] + dp[1])
                if block_dic[np] in ava:
                    G.add_edge(p, np)
        if val == '@':
            starts.append(p)
        if val == 'S':
            goals.append(p)
    add = 0
    for start in starts:
        for goal in goals:
            if nx.has_path(G, start, goal):
                add += nx.shortest_path_length(G, start, goal)
    mul *= add
print(mul)

