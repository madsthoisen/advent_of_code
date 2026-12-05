from itertools import product
from collections import defaultdict

with open("input") as f:
    buttons = {i: b[1:-1] for i, b in enumerate(f.read().split())}

def press(b, val):
    if b.isdigit():
        return str(val) + b
    if b.startswith("*"):
        return str(int(val) * int(b[1:]))
    if b.startswith("/"):
        return str(int(val) // int(b[1:]))
    if b[1:3] == "->":
        return val.replace(b[0], b[3])
    if b == "oct":
        return oct(int(val))[2:]
    if b == "bksp":
        return val[:-1] if len(val) > 1 else "0"

# part I
ans = set()
for rep in range(4):
    for seq in product(buttons.keys(), repeat=rep):
        val = "0"
        for b in seq:
            val = int(press(buttons[b], str(val)))
        ans.add(val)
print(sum(int(x) for x in ans))


# part II
d = defaultdict(set)
for x in range(10000):
    for i, b in buttons.items():
        y = press(b, str(x))
        if len(y) > 4:
            d[x].add(int(x))
        else:
            d[x].add(int(y))

# bfs
q = [0]
visited = {0}
while q:
    x = q.pop(0)
    for y in d[x]:
        if y not in visited:
            visited.add(y)
            q.append(y)
print(sum(set(visited)))
